"""Lecteur MP3 local asynchrone, avec arrêt coopératif, pause et seek de ±2 s."""
from __future__ import annotations

import logging
import os
import threading
from abc import ABC, abstractmethod
from pathlib import Path
from typing import Any

logger = logging.getLogger(__name__)

# Pas de recherche (seek) en secondes, appliqué par seek_forward / seek_backward.
SEEK_STEP_SECONDS = 2.0


class Mp3Reader(ABC):
    """Contrat du lecteur MP3 : démarrer, arrêter, inspecter et attendre."""

    @abstractmethod
    def play(self, path: str) -> None:
        'Démarre la lecture du fichier indiqué.'
        raise NotImplementedError

    @abstractmethod
    def stop(self) -> None:
        'Arrête la lecture en cours.'
        raise NotImplementedError

    @property
    @abstractmethod
    def is_playing(self) -> bool:
        'Indique si une lecture est en cours.'
        raise NotImplementedError

    @abstractmethod
    def wait(self, timeout: float | None = None) -> bool:
        'Attend la fin de lecture ou l’expiration du délai.'
        raise NotImplementedError

    # Méthodes optionnelles (non abstraites) : les lecteurs existants restent valides.
    def pause(self) -> None:
        'Met en pause si pris en charge ; sans effet par défaut.'
        return None

    def resume(self) -> None:
        'Reprend la lecture si pris en charge ; sans effet par défaut.'
        return None

    def seek_forward(self) -> None:
        'Avance si pris en charge ; sans effet par défaut.'
        return None

    def seek_backward(self) -> None:
        'Recule si pris en charge ; sans effet par défaut.'
        return None

    @property
    def is_paused(self) -> bool:
        'Indique si le lecteur est en pause.'
        return False


class _Playback:
    """État d'une lecture. `lock` ne protège que des entiers/booléens : jamais d'appel miniaudio dessous."""

    def __init__(self, path: str) -> None:
        'Initialise l’état partagé d’une lecture.'
        self.path = path
        self.lock = threading.Lock()
        self.stop_event = threading.Event()
        self.done = threading.Event()
        self.paused = False
        self.frame = 0                 # position courante, en frames PCM
        self.pending_seconds = 0.0     # seeks demandés, appliqués par le callback audio


class MiniaudioMp3Reader(Mp3Reader):
    """Lit un fichier MP3 local via miniaudio (le téléchargement est externe)."""

    def __init__(self) -> None:
        'Initialise le lecteur et ses verrous.'
        self._lock = threading.RLock()
        self._thread: threading.Thread | None = None
        self._playback: _Playback | None = None
        self._device: Any = None
        # Observateur facultatif pour l’interface : visible, lecture, pause.
        self.on_playback_status: Any = None

    def set_on_playback_status(self, callback: Any | None) -> None:
        'Enregistre un observateur facultatif de l’état de lecture.'
        self.on_playback_status = callback

    @property
    def is_playing(self) -> bool:
        'Indique si le thread de lecture est actif.'
        with self._lock:
            pb = self._playback
        return pb is not None and not pb.done.is_set()

    @property
    def is_paused(self) -> bool:
        'Indique si la lecture active est en pause.'
        pb = self._current()
        if pb is None or pb.done.is_set():
            return False
        with pb.lock:
            return pb.paused

    def play(self, path: str) -> None:
        """Démarre la lecture d'un fichier MP3 local existant."""
        if not isinstance(path, (str, os.PathLike)):
            raise ValueError("Le chemin MP3 doit désigner un fichier local existant.")
        file_path = Path(path)
        if file_path.suffix.lower() != ".mp3" or not file_path.is_file():
            raise ValueError("Le chemin MP3 doit désigner un fichier local .mp3 existant.")

        self.stop()
        playback = _Playback(str(file_path))
        thread = threading.Thread(
            target=self._play_file,
            args=(playback,),
            name="Mp3Reader",
            daemon=True,
        )
        with self._lock:
            self._playback = playback
            self._thread = thread
        thread.start()

    def stop(self) -> None:
        """Demande l'arrêt, ferme la sortie et attend le thread au plus 0,5 s."""
        with self._lock:
            pb, thread, device = self._playback, self._thread, self._device
            if pb is not None:
                pb.stop_event.set()
            self._device = None
        # Aucun appel miniaudio (y compris stop/close) ne se fait sous _lock.
        if pb is not None:
            self._notify_playback_status(pb)
        self._close_device(device)
        if thread is not None and thread is not threading.current_thread():
            thread.join(timeout=0.5)

    def wait(self, timeout: float | None = None) -> bool:
        """Attend la fin de la lecture courante; True signifie qu'elle est terminée."""
        with self._lock:
            pb = self._playback
        if pb is None:
            return True
        return pb.done.wait(timeout)

    def pause(self) -> None:
        """Met en pause la lecture courante ; sans effet si rien ne joue."""
        self._set_paused(True)

    def resume(self) -> None:
        """Reprend la lecture ; sans effet si rien n'est en pause."""
        self._set_paused(False)

    def seek_forward(self) -> None:
        """Avance de SEEK_STEP_SECONDS ; fonctionne aussi pendant une pause."""
        self._request_seek(SEEK_STEP_SECONDS)

    def seek_backward(self) -> None:
        """Recule de SEEK_STEP_SECONDS, borné au début du fichier."""
        self._request_seek(-SEEK_STEP_SECONDS)

    def _current(self) -> _Playback | None:
        'Renvoie l’état de lecture courant.'
        with self._lock:
            return self._playback

    def _set_paused(self, value: bool) -> None:
        'Met en pause ou reprend la lecture active.'
        pb = self._current()
        if pb is None or pb.done.is_set() or pb.stop_event.is_set():
            return
        with pb.lock:
            pb.paused = value
        self._notify_playback_status(pb)

    def _notify_playback_status(self, pb: _Playback) -> None:
        'Notifie l’état courant ; seuls les MP3 cloud affichent les commandes.'
        if self._current() is not pb:
            return
        with pb.lock:
            paused = pb.paused
        is_cloud_mp3 = Path(pb.path).name.startswith("mael_cloud_") and Path(pb.path).suffix.lower() == ".mp3"
        visible = is_cloud_mp3 and not pb.done.is_set() and not pb.stop_event.is_set()
        callback = self.on_playback_status
        if callback is not None:
            try:
                callback({"visible": visible, "playing": visible and not paused,
                          "paused": visible and paused})
            except Exception:
                logger.exception("Erreur du callback d'état de lecture MP3.")

    def _request_seek(self, delta_seconds: float) -> None:
        'Demande un déplacement relatif dans le fichier audio.'
        pb = self._current()
        if pb is None or pb.done.is_set() or pb.stop_event.is_set():
            return
        with pb.lock:
            # Les seeks sont cumulés et convertis en frames par le callback, une fois
            # le sample rate connu (le décodage peut ne pas être terminé).
            pb.pending_seconds += delta_seconds

    def _play_file(self, pb: _Playback) -> None:
        'Décode et joue le fichier dans un thread dédié.'
        path = pb.path
        device = stream = None
        ended = threading.Event()
        try:
            import miniaudio

            decoded = miniaudio.decode_file(path)
            if pb.stop_event.is_set():
                return

            total = decoded.num_frames
            nchannels = decoded.nchannels
            width = decoded.sample_width
            # Silence : 0 pour les formats signés/flottants, 0x80 pour l'8 bits non signé.
            silence_byte = 0x80 if decoded.sample_format == miniaudio.SampleFormat.UNSIGNED8 else 0x00

            def next_chunk(requested: int) -> bytes | None:
                """Retourne les octets à jouer, b"" si rien, None si la fin est atteinte."""
                with pb.lock:
                    if pb.pending_seconds:
                        shift = round(pb.pending_seconds * decoded.sample_rate)
                        pb.pending_seconds = 0.0
                        pb.frame = min(max(pb.frame + shift, 0), total)
                    paused = pb.paused
                    if not paused:
                        if pb.frame >= total:
                            return None
                        count = min(requested, total - pb.frame)
                        if count <= 0:
                            return b""
                        first = pb.frame * nchannels
                        pb.frame += count
                if paused:
                    if requested <= 0:
                        return b""
                    return bytes([silence_byte]) * (requested * nchannels * width)
                last = first + count * nchannels
                return decoded.samples[first:last].tobytes()

            def pcm_stream():
                # Callback miniaudio : n'utilise que pb.lock (jamais tenu pendant un appel miniaudio).
                'Fournit les blocs PCM jusqu’à l’arrêt ou la fin.'
                try:
                    requested = yield b""
                    while not pb.stop_event.is_set():
                        chunk = next_chunk(requested)
                        if chunk is None:
                            break
                        requested = yield chunk
                finally:
                    ended.set()

            stream = pcm_stream()
            next(stream)
            device = miniaudio.PlaybackDevice(
                output_format=decoded.sample_format,
                nchannels=nchannels,
                sample_rate=decoded.sample_rate,
            )
            with self._lock:
                # Enregistré même si stop() a déjà eu lieu : le finally le fermera.
                self._device = device
            if pb.stop_event.is_set():
                return

            # start peut exécuter le callback synchrone; ne jamais le tenir sous _lock.
            device.start(stream)
            self._notify_playback_status(pb)
            # Attente par tranches : après stop(), le générateur n'est pas forcément
            # fermé par miniaudio; on doit donc revérifier stop_event régulièrement.
            while not ended.wait(0.05):
                if pb.stop_event.is_set():
                    break
        except Exception:
            if not pb.stop_event.is_set():
                logger.exception("Impossible de lire le MP3 local : %s", path)
        finally:
            if stream is not None:
                try:
                    stream.close()
                except Exception:
                    pass
            with self._lock:
                owned = device if device is not None and self._device is device else None
                if owned is not None:
                    self._device = None
            self._close_device(owned)
            # Les MP3 téléchargés par Mp3Fetch sont conservés par MaelScan pour
            # permettre une répétition sans nouveau téléchargement. Le lecteur ne
            # possède pas ces fichiers et ne les supprime donc pas à la fin.
            pb.done.set()
            self._notify_playback_status(pb)

    @staticmethod
    def _close_device(device: Any) -> None:
        'Arrête puis ferme le périphérique audio.'
        if device is None:
            return
        try:
            device.stop()
        except Exception:
            logger.debug("Le périphérique audio était déjà arrêté.", exc_info=True)
        try:
            device.close()
        except Exception:
            logger.exception("Impossible de fermer le périphérique audio.")


def create_mp3_reader(**kwargs: Any) -> Mp3Reader:
    """Crée le lecteur matériel à chargement différé."""
    if kwargs:
        raise TypeError("create_mp3_reader n'accepte aucun argument.")
    return MiniaudioMp3Reader()
