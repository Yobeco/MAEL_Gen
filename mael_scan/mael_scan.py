"""Orchestrateur MAEL Scan, seul décideur des enchaînements audio."""
from __future__ import annotations

import logging
import os
import threading
from dataclasses import replace
from typing import Any

from verif_pdf.qr_dto import CloudItem, ScanStatus, TtsItem, TtsSetup, WifiItem
from mael_scan.wifi_setup import WifiSetup
from tts_setup import TtsSetupBuilder
from mode_msg import MsgKey, get_mode_message

logger = logging.getLogger(__name__)


class MaelScan:
    """Coordonne scanner, parsing, synthèse et lecture séquentielle."""

    SPEED_PCT_NORMAL = 100
    SPEED_PCT_SLOW = 70
    PAUSE_NORMAL = 0.05
    PAUSE_SLOW = 0.4
    PAUSE_FACT_NORMAL = 0.3
    PAUSE_FACT_SLOW = 0.5
    PAUSE_REPEAT = 1.0
    PAUSE_MIN = 0.3
    PAUSE_MAX = 4.0

    def __init__(self, tts_player: Any, wifi_setup: WifiSetup | None = None,
                 scanner: Any | None = None, mp3_fetch: Any | None = None,
                 on_scan_status: Any | None = None, reader: Any | None = None) -> None:
        'Configure les composants de scan, de synthèse et de lecture.'
        self.tts_player = tts_player
        self.wifi_setup = wifi_setup or WifiSetup()
        self.scanner = scanner
        self.mp3_fetch = mp3_fetch
        self.on_scan_status = on_scan_status
        self.tts_setup_builder = TtsSetupBuilder()
        self.last_tts_item: TtsItem | None = None
        self.last_scan_lang = "fr"
        self.last_tts_setup: TtsSetup | None = None
        if reader is None:
            from mael_scan.mp3_read import create_mp3_reader
            reader = create_mp3_reader()
        self.reader = reader
        self._generation = 0
        self._generation_lock = threading.RLock()
        self._cloud_lock = threading.RLock()
        self._last_cloud_item: CloudItem | None = None
        self._last_cloud_path: str | None = None
        self._cancel = threading.Event()
        self._thread: threading.Thread | None = None

    def stop(self) -> None:
        """Interrompt la lecture et invalide toute action audio en cours."""
        with self._generation_lock:
            self.reader.stop()
            self._generation += 1
            self._cancel.set()

    @property
    def current_generation(self) -> int:
        'Jeton de requête courant, utilisé pour écarter les statuts périmés.'
        with self._generation_lock:
            return self._generation

    def _publish_scan_status(self, message: str, generation: int,
                             event: threading.Event) -> None:
        'Publie le statut uniquement si la requête le possède encore.'
        callback = self.on_scan_status
        if callback is None:
            return
        with self._generation_lock:
            if generation != self._generation or event.is_set():
                return
            callback(ScanStatus(message, generation))

    def _new_request(self) -> tuple[int, threading.Event]:
        """Interrompt l'audio précédent et réserve un jeton de requête neuf."""
        with self._generation_lock:
            self.reader.stop()
            self._generation += 1
            self._cancel.set()
            self._cancel = threading.Event()
            return self._generation, self._cancel

    def _current(self, generation: int, event: threading.Event) -> bool:
        'Indique si cette requête reste active.'
        with self._generation_lock:
            return generation == self._generation and not event.is_set()

    def scan(self, source: object | None = None) -> list[TtsItem | CloudItem | WifiItem]:
        """Scanne et analyse les QR; exécute leurs actions audio en fond."""
        generation, event = self._new_request()
        if self.scanner is None:
            from mael_scan.scanner_factory import create_scanner
            self.scanner = create_scanner("pc_pdf" if source is not None else None)
        raws = self.scanner.scan(source)
        from verif_pdf.qr_parse import MODE_LIRE, parse_all
        items = parse_all(raws)
        # Les suffixes de mode sont des métadonnées, pas l’identifiant Drive.
        for index, item in enumerate(items):
            if isinstance(item, CloudItem) and item.mode == "gd":
                for suffix in ("#d", "#e", "#c"):
                    if item.id.endswith(suffix):
                        items[index] = replace(item, id=item.id[:-len(suffix)])
                        break
        self.last_tts_item = None
        self.last_tts_setup = None
        # Le temporaire cloud reste utilisable pendant une nouvelle tentative.
        # Il n’est remplacé et supprimé qu’après le succès du téléchargement.
        actions: list[tuple[str, Any]] = []
        for item in items:
            if isinstance(item, TtsItem):
                self.last_tts_item = item
                self.last_scan_lang = item.lang or "fr"
                setup = self.tts_setup_builder.build(item)
                self.last_tts_setup = setup
                actions.append(("tts", setup))
            elif isinstance(item, WifiItem):
                wifi_label = get_mode_message(MsgKey.SCAN_QR_WIFI, "fr")
                wifi_tts_item = TtsItem(
                    raw=item.raw, original=item.raw.text, text=wifi_label,
                    lang="fr", mode=MODE_LIRE,
                )
                setup = replace(
                    self.tts_setup_builder.build(wifi_tts_item),
                    mode=MODE_LIRE, lang="fr", list_gds=(wifi_label,),
                    to_pronounce=(wifi_label,), to_show=wifi_label,
                )
                self.last_tts_setup = setup
                self.wifi_setup.apply(item)
                actions.append(("tts", setup))
            elif isinstance(item, CloudItem):
                actions.append(("cloud", item))
        self._thread = threading.Thread(
            target=self._run_actions, args=(actions, generation, event),
            name="MaelScanAudio", daemon=True,
        )
        self._thread.start()
        return items

    def _run_actions(self, actions: list[tuple[str, Any]], generation: int,
                     event: threading.Event, slow: bool = False) -> None:
        'Exécute les actions audio dans l’ordre jusqu’à annulation ou erreur.'
        for kind, item in actions:
            if not self._current(generation, event):
                return
            try:
                if kind == "cloud":
                    self._play_cloud(item, generation, event)
                elif kind == "cloud_repeat":
                    self._play_cloud(item, generation, event, reuse_retained=True)
                else:
                    self._play_setup(item, slow, generation, event)
            except Exception:
                if self._current(generation, event):
                    logger.exception("Erreur pendant l'action audio MAEL Scan.")

    def _retain_cloud(self, item: CloudItem, path: str, generation: int,
                      event: threading.Event) -> tuple[bool, str | None]:
        """Remplace le temporaire retenu et renvoie l’ancien chemin à nettoyer."""
        with self._generation_lock:
            if generation != self._generation or event.is_set():
                return False, None
            with self._cloud_lock:
                previous_path = self._last_cloud_path
                self._last_cloud_path = path
                self._last_cloud_item = item
        return True, previous_path

    def _play_cloud(self, item: CloudItem, generation: int, event: threading.Event,
                    reuse_retained: bool = False) -> None:
        """Lit le MP3 cloud retenu ou, si nécessaire, le télécharge."""
        lang = self.last_scan_lang or "fr"
        if reuse_retained:
            with self._cloud_lock:
                retained_item, retained_path = self._last_cloud_item, self._last_cloud_path
            if retained_item == item and retained_path and os.path.isfile(retained_path):
                if self._current(generation, event) and self._play_if_current(retained_path, generation, event):
                    self._publish_cloud_playing(lang, generation, event, True)
                    try:
                        self._wait_reader(generation, event)
                    finally:
                        self._publish_cloud_playing(lang, generation, event, False)
                return
        def download_start() -> None:
            'Publie le début du téléchargement cloud.'
            self._publish_scan_status(
                get_mode_message(MsgKey.MODE_MP3_TELECHARGEMENT, lang),
                generation, event,
            )

        def download_end() -> None:
            'Efface le statut de téléchargement cloud.'
            self._publish_scan_status("", generation, event)

        if self.mp3_fetch is None:
            from mael_scan.mp3_fetch import Mp3Fetch
            self.mp3_fetch = Mp3Fetch(
                on_download_start=download_start, on_download_end=download_end
            )
        else:
            if hasattr(self.mp3_fetch, "on_download_start"):
                self.mp3_fetch.on_download_start = download_start
            if hasattr(self.mp3_fetch, "on_download_end"):
                self.mp3_fetch.on_download_end = download_end

        try:
            path = self.mp3_fetch.fetch(item)
        except Exception:
            self._publish_scan_status(
                get_mode_message(MsgKey.MODE_MP3_ERREUR, lang),
                generation, event,
            )
            raise

        if not self._current(generation, event):
            try:
                os.unlink(path)
            except OSError:
                pass
            return
        # Démarrer le nouveau MP3 avant de remplacer le fichier retenu : si
        # le lecteur refuse le fichier, l’ancien téléchargement reste intact.
        try:
            started = self._play_if_current(path, generation, event)
        except Exception:
            try:
                os.unlink(path)
            except OSError:
                pass
            raise
        if not started:
            try:
                os.unlink(path)
            except OSError:
                pass
            return
        retained, previous_path = self._retain_cloud(item, path, generation, event)
        if not retained:
            try:
                os.unlink(path)
            except OSError:
                pass
            return
        if previous_path and previous_path != path:
            try:
                os.unlink(previous_path)
            except FileNotFoundError:
                pass
            except OSError:
                logger.warning("Impossible de supprimer l’ancien MP3 temporaire %s", previous_path)
        self._publish_cloud_playing(lang, generation, event, True)
        try:
            self._wait_reader(generation, event)
        finally:
            self._publish_cloud_playing(lang, generation, event, False)

    def _publish_cloud_playing(self, lang: str | None, generation: int,
                               event: threading.Event, playing: bool) -> None:
        """Affiche le libellé cloud localisé pendant la lecture du MP3."""
        message = get_mode_message(MsgKey.MODE_DRIVE, lang) if playing else ""
        self._publish_scan_status(message, generation, event)

    def _play_setup(self, setup: TtsSetup, slow: bool, generation: int,
                    event: threading.Event) -> None:
        'Joue le contenu préparé, avec pauses adaptées au mode.'
        if setup.lang is None or not self._current(generation, event):
            return
        if setup.mode == "dicter":
            self._play_dicter(setup, slow, generation, event)
            return
        pause = self.PAUSE_SLOW if slow else self.PAUSE_NORMAL
        for text in setup.to_pronounce:
            if not self._current(generation, event):
                return
            speed = self.SPEED_PCT_SLOW if slow else self.SPEED_PCT_NORMAL
            if not text or not text.strip():
                continue
            path = self.tts_player.synthesize(text, setup.lang, speed=speed)
            if not self._current(generation, event):
                return
            if not self._play_if_current(path, generation, event):
                return
            if not self._wait_reader(generation, event):
                return
            if event.wait(pause):
                return

    def _play_dicter(self, setup: TtsSetup, slow: bool, generation: int,
                     event: threading.Event) -> None:
        """Dicte les GDS, avec répétition lente et pauses interruptibles."""
        if len(setup.to_pronounce) != len(setup.list_gds):
            raise ValueError("En mode dicter, to_pronounce et list_gds doivent avoir la même longueur.")
        if setup.lang is None:
            return
        factor = self.PAUSE_FACT_SLOW if slow else self.PAUSE_FACT_NORMAL
        for index, text in enumerate(setup.to_pronounce):
            if not self._current(generation, event):
                return
            path = self.tts_player.synthesize(text, setup.lang, speed=self.SPEED_PCT_NORMAL)
            if not self._current(generation, event):
                return
            if not self._play_if_current(path, generation, event):
                return
            if not self._wait_reader(generation, event):
                return
            if slow:
                if event.wait(self.PAUSE_REPEAT) or not self._current(generation, event):
                    return
                path = self.tts_player.synthesize(text, setup.lang, speed=self.SPEED_PCT_SLOW)
                if not self._current(generation, event):
                    return
                if not self._play_if_current(path, generation, event):
                    return
                if not self._wait_reader(generation, event):
                    return
            pause = max(self.PAUSE_MIN, min(self.PAUSE_MAX, len(setup.list_gds[index]) * factor))
            if event.wait(pause):
                return

    def _play_if_current(self, path: str, generation: int, event: threading.Event) -> bool:
        """Publie un nouveau son de façon atomique vis-à-vis d'un scan concurrent."""
        with self._generation_lock:
            if generation != self._generation or event.is_set():
                return False
            self.reader.play(path)
            return True

    def _wait_reader(self, generation: int, event: threading.Event) -> bool:
        """Attend le segment audio sans empêcher stop() d'interrompre la lecture."""
        while self._current(generation, event):
            waiter = getattr(self.reader, "wait", None)
            if waiter is not None:
                try:
                    finished = waiter(timeout=0.05)
                except TypeError:
                    finished = waiter(0.05)
                # False signifie seulement que le délai de polling a expiré,
                # pas que le segment audio est terminé. Continuer à attendre
                # en vérifiant entre-temps le jeton d'annulation.
                if finished:
                    return self._current(generation, event)
                continue
            if not getattr(self.reader, "is_playing", False):
                return True
            if event.wait(0.05):
                return False
        return False

    def repeat(self, slow: bool = False) -> None:
        """Rejoue le dernier TtsSetup à vitesse normale ou lente."""
        if self.last_tts_setup is None:
            return
        generation, event = self._new_request()
        self._thread = threading.Thread(
            target=self._run_actions, args=([("tts", self.last_tts_setup)], generation, event, slow),
            name="MaelScanRepeat", daemon=True,
        )
        self._thread.start()

    def repeat_cloud(self, item: CloudItem) -> None:
        """Répète un MP3 Drive en réutilisant le fichier téléchargé s'il existe.

        Un nouveau téléchargement n'est nécessaire que si aucun fichier retenu
        ne correspond à cet élément (par exemple après une reprise de service).
        """
        if not isinstance(item, CloudItem):
            raise TypeError("repeat_cloud attend un CloudItem.")
        generation, event = self._new_request()
        self._thread = threading.Thread(
            target=self._run_actions,
            args=([("cloud_repeat", item)], generation, event),
            name="MaelScanRepeatCloud", daemon=True,
        )
        self._thread.start()

    def repeat_slow(self) -> None:
        """Relit le dernier TtsSetup à vitesse lente."""
        self.repeat(slow=True)


def scan(tts_player: Any, source: object | None = None,
         wifi_setup: WifiSetup | None = None, scanner: Any | None = None,
         mp3_fetch: Any | None = None, reader: Any | None = None) -> list[TtsItem | CloudItem | WifiItem]:
    """Point d'entrée fonctionnel pratique pour un scan ponctuel."""
    return MaelScan(tts_player, wifi_setup=wifi_setup, scanner=scanner,
                    mp3_fetch=mp3_fetch, reader=reader).scan(source)
