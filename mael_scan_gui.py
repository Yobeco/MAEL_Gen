"""Interface tkinter verticale pour MAEL Scan (360 × 640, fixe)."""
from __future__ import annotations

import logging
import queue
import threading
from pathlib import Path
from typing import Any

from verif_pdf.qr_dto import ScanStatus
from mode_msg import MsgKey, get_mode_message


class MaelController:
    """Logique indépendante de la vue; `scan_service` suit l'API MaelScan."""

    def __init__(self, scan_service: Any) -> None:
        'Associe le service de scan et initialise l’action répétable.'
        self.scan_service = scan_service
        self.last_setup = None
        self.last_cloud_item = None
        self.last_action: str | None = None

    @property
    def can_repeat(self) -> bool:
        'Indique si la dernière action peut être répétée.'
        if self.last_action == "cloud":
            return callable(getattr(self.scan_service, "repeat_cloud", None))
        return self.last_action == "tts" and self.last_setup is not None

    def on_scan(self) -> ScanStatus:
        # Invalider l'action précédente avant une nouvelle tentative de scan, pour
        # ou un résultat vide ne laisse pas une répétition périmée.
        'Lance un scan et mémorise son action répétable.'
        self.last_action = None
        self.last_cloud_item = None
        items = self.scan_service.scan()
        self.last_setup = (getattr(self.scan_service, "last_tts_setup", None)
                           if items else None)
        try:
            from verif_pdf.qr_dto import CloudItem, TtsItem, WifiItem
            for item in items or ():
                if isinstance(item, CloudItem):
                    self.last_action = "cloud"
                    self.last_cloud_item = item
                elif isinstance(item, (TtsItem, WifiItem)):
                    self.last_action = "tts"
                    self.last_cloud_item = None
        except ImportError:
            # Autorise l’import de l’interface sans le paquet DTO QR ; dans l’application,
            # ce paquet fournit les types DTO utilisés pour le routage.
            pass
        # TtsSetup.to_show concerne les QR TTS ; le statut cloud
        # est publié séparément par MaelScan via ScanStatus.
        message = (self.last_setup.to_show
                   if self.last_action == "tts" and self.last_setup is not None else "")
        generation = getattr(self.scan_service, "current_generation", None)
        return ScanStatus(message, generation)

    def on_repeat(self, slow: bool = False) -> None:
        # Fige la cible avant l’appel asynchrone au service.
        'Répète la dernière action TTS ou cloud.'
        action, cloud_item, setup = self.last_action, self.last_cloud_item, self.last_setup
        if action == "cloud" and cloud_item is not None:
            repeat_cloud = getattr(self.scan_service, "repeat_cloud", None)
            if callable(repeat_cloud):
                repeat_cloud(cloud_item)
            return
        if action == "tts" and setup is not None:
            self.scan_service.repeat(slow=slow)

    def toggle_play_pause(self) -> None:
        'Bascule entre pause et reprise de la lecture.'
        reader = getattr(self.scan_service, "reader", None)
        if reader is None:
            return
        paused = bool(getattr(reader, "is_paused", False))
        method = getattr(reader, "resume" if paused else "pause", None)
        if callable(method):
            method()

    def seek_backward(self) -> None:
        'Recule dans la lecture si le lecteur le permet.'
        reader = getattr(self.scan_service, "reader", None)
        method = getattr(reader, "seek_backward", None)
        if callable(method):
            method()

    def seek_forward(self) -> None:
        'Avance dans la lecture si le lecteur le permet.'
        reader = getattr(self.scan_service, "reader", None)
        method = getattr(reader, "seek_forward", None)
        if callable(method):
            method()


class MaelGui:
    """Fenêtre verticale simulant un téléphone, avec ressources PNG facultatives."""

    WIDTH = 360
    HEIGHT = 750
    BLUE = "#238ffe"
    ASSETS = Path(__file__).resolve().parent / "mael_scan_assets"

    def __init__(self, controller: MaelController, root: Any | None = None) -> None:
        'Construit la fenêtre et relie les callbacks de statut.'
        import tkinter as tk

        self.tk = tk
        self.root = root or tk.Tk()
        self.controller = controller
        if hasattr(self.controller.scan_service, "on_scan_status"):
            self.controller.scan_service.on_scan_status = self._queue_audio_status
        self._status_events: queue.Queue[tuple[int, ScanStatus]] = queue.Queue()
        self._status_epoch = 0
        self._events: queue.Queue[tuple[str, Any]] = queue.Queue()
        self._busy = False
        self._images: dict[str, Any] = {}
        self._transport_images: dict[str, Any] = {}
        reader = getattr(self.controller.scan_service, "reader", None)
        if reader is not None:
            setter = getattr(reader, "set_on_playback_status", None)
            try:
                if callable(setter):
                    setter(self._queue_playback_status)
                else:
                    reader.on_playback_status = self._queue_playback_status
            except (AttributeError, TypeError):
                logging.debug("Le lecteur MP3 n'accepte pas les notifications d'état.")

        self.root.title("MAEL Scan")
        self.root.geometry(f"{self.WIDTH}x{self.HEIGHT}")
        self.root.resizable(False, False)
        self.root.configure(bg="white")
        self.root.grid_columnconfigure(0, weight=1)
        self.root.grid_rowconfigure(0, weight=0)
        self.root.grid_rowconfigure(1, weight=1)
        self.root.grid_rowconfigure(2, weight=0)

        self._build_header()
        self._build_body()
        self._build_footer()
        self.root.protocol("WM_DELETE_WINDOW", self._on_close)
        self.root.after(80, self._poll_events)

    def _load_image(self, filename: str, *, qr_limit: bool = False) -> Any | None:
        'Charge une image d’interface, si elle existe.'
        path = self.ASSETS / filename
        try:
            image = self.tk.PhotoImage(file=str(path))
            if qr_limit and image.width() > 32:
                divisor = max(1, (image.width() + 31) // 32)
                image = image.subsample(divisor, divisor)
            self._images[filename] = image
            return image
        except Exception as exc:
            logging.warning("Image MAEL indisponible (%s) : %s", path, exc)
            return None

    def _build_header(self) -> None:
        'Construit l’en-tête de la fenêtre.'
        tk = self.tk
        header = tk.Frame(self.root, bg=self.BLUE, height=38, highlightthickness=0)
        header.grid(row=0, column=0, sticky="ew")
        header.grid_propagate(False)
        # Garde les commandes latérales à leur largeur ; le titre occupe le reste.
        header.grid_columnconfigure(0, weight=0)
        header.grid_columnconfigure(1, weight=1)
        header.grid_columnconfigure(2, weight=0)
        header.grid_rowconfigure(0, weight=1)
        left = tk.Frame(header, bg=self.BLUE, bd=0, highlightthickness=0)
        left.grid(row=0, column=0, sticky="w", padx=2, pady=3)
        language = self._load_image("langues_32px.png")
        if language:
            tk.Label(left, image=language, bg=self.BLUE, bd=0).pack(side="left")
        title = tk.Label(header, text="MAEL Scan", bg=self.BLUE, fg="white",
                         font=("Arial", 18, "bold"), bd=0)
        title.grid(row=0, column=1, sticky="nsew")
        right = tk.Frame(header, bg=self.BLUE, bd=0, highlightthickness=0)
        right.grid(row=0, column=2, sticky="e", padx=2, pady=3)
        tk.Label(right, text="V 6.0", bg=self.BLUE, fg="white",
                 font=("Arial", 8), bd=0).pack(side="left", padx=(0, 2))
        qr = self._load_image("qr-scan-svgrepo-com.png", qr_limit=True)
        if qr:
            tk.Label(right, image=qr, bg=self.BLUE, bd=0).pack(side="left")

    def _build_body(self) -> None:
        'Construit la zone centrale et ses commandes.'
        tk = self.tk
        body = tk.Frame(self.root, bg="white", bd=0, highlightthickness=0)
        body.grid(row=1, column=0, sticky="nsew", padx=12, pady=(5, 7))
        body.grid_columnconfigure(0, weight=1)
        # Contenu en haut, puis zone centrale répartie équitablement entre les actions.
        body.grid_rowconfigure(0, weight=0)
        body.grid_rowconfigure(1, weight=0)
        for row in (2, 3, 4):
            body.grid_rowconfigure(row, weight=1, uniform="actions")

        self.text = tk.Text(body, wrap="word", height=5, state="disabled",
                            bg="white", fg="black", font=("Arial", 18),
                            relief="flat", borderwidth=0, highlightthickness=1,
                            highlightbackground="#a0a0a0", highlightcolor="#a0a0a0",
                            padx=8, pady=6)
        self.text.grid(row=0, column=0, sticky="ew", pady=(0, 5))

        self._build_frame1a(body, 1)

        self.scan_button = self._make_button(body, "Scanner.png", "Scanner", self._start_scan, 2)
        self.repeat_button = self._make_button(
            body, "Reecouter.png", "Répéter", lambda: self._start_repeat(False), 3,
            state="disabled")
        self.slow_button = self._make_button(
            body, "Lent.png", "Répéter lentement", lambda: self._start_repeat(True), 4,
            state="disabled")

    def _build_frame1a(self, parent: Any, row: int) -> None:
        'Construit les commandes de lecture MP3 cloud, masquées avant lecture.'
        tk = self.tk
        frame1a = tk.Frame(parent, bg="white", bd=0, highlightthickness=0)
        self._transport_frame = frame1a
        frame1a.grid(row=row, column=0, sticky="ew", pady=3)
        frame1a.grid_columnconfigure(0, weight=1)
        frame1a.grid_columnconfigure(1, weight=1)
        frame1a.grid_columnconfigure(2, weight=1)
        self._transport_images["playing"] = self._load_image("Pause.png")
        self._transport_images["paused"] = self._load_image("Play.png")
        self._transport_buttons = {
            "back": self._make_transport_button(
                frame1a, "Back2s.png", "◀◀", 0, self.controller.seek_backward),
            "play": self._make_transport_button(
                frame1a, "Pause.png", "▶", 1, self.controller.toggle_play_pause),
            "forward": self._make_transport_button(
                frame1a, "Foward2s.png", "▶▶", 2, self.controller.seek_forward),
        }
        # Ne modifie la disposition que pendant la lecture MP3 cloud.
        frame1a.grid_remove()

    def _make_transport_button(self, parent: Any, filename: str, fallback: str,
                               column: int, command: Any) -> Any:
        'Crée un bouton de commande de lecture.'
        image = self._load_image(filename)
        options = dict(command=command, bg="white", activebackground="white",
                       disabledforeground="#999999", relief="flat", borderwidth=0,
                       highlightthickness=0, bd=0, padx=0, pady=0, takefocus=0)
        if image is not None:
            options["image"] = image
        else:
            options.update(text=fallback, font=("Arial", 13))
        button = self.tk.Button(parent, **options)
        button.grid(row=0, column=column, sticky="nsew")
        return button

    def _make_button(self, parent: Any, filename: str, label: str, command: Any,
                     row: int, state: str = "normal") -> Any:
        'Crée un bouton d’action principal.'
        image = self._load_image(filename)
        options = dict(command=command, state=state, bg="white", activebackground="white",
                       disabledforeground="#999999", relief="flat", borderwidth=0,
                       highlightthickness=0, bd=0, padx=0, pady=0, takefocus=0)
        if image is not None:
            options["image"] = image
        else:
            options.update(text=label, font=("Arial", 13))
        button = self.tk.Button(parent, **options)
        button.grid(row=row, column=0, sticky="nsew", pady=3)
        return button

    def _build_footer(self) -> None:
        'Construit le pied de fenêtre et son logo.'
        tk = self.tk
        footer = tk.Frame(self.root, bg="white", height=38, bd=0, highlightthickness=0)
        footer.grid(row=2, column=0, sticky="ew")
        footer.grid_propagate(False)
        centered = tk.Frame(footer, bg="white", bd=0, highlightthickness=0)
        centered.place(relx=0.5, rely=0.5, anchor="center")
        logo = self._load_image("logo_lvh_32px.png")
        if logo:
            tk.Label(centered, image=logo, bg="white", bd=0).pack(side="left", padx=(0, 5))
        tk.Label(centered, text="Auteur : Yonnel Bécognée - Licence GNU GPL V3",
                 bg="white", fg="black", font=("Arial", 8), bd=0).pack(side="left")

    def _consume_scan_status(self, status: ScanStatus, epoch: int) -> None:
        'Applique sur le fil Tk les statuts de la requête active.'
        if not isinstance(status, ScanStatus):
            raise TypeError("Le canal ScanStatus n'accepte que des objets ScanStatus.")
        if epoch != self._status_epoch:
            return
        current = getattr(self.controller.scan_service, "current_generation", None)
        if status.generation is not None and current is not None and status.generation != current:
            return
        self.text.configure(state="normal")
        self.text.delete("1.0", "end")
        self.text.insert("1.0", status.message)
        self.text.configure(state="disabled")
        self._resize_text_to_content()

    def _submit_scan_status(self, status: ScanStatus, epoch: int | None = None) -> None:
        'Ajoute un statut à la file avec son jeton d’opération.'
        if not isinstance(status, ScanStatus):
            raise TypeError("Le canal ScanStatus n'accepte que des objets ScanStatus.")
        self._status_events.put((self._status_epoch if epoch is None else epoch, status))

    def _resize_text_to_content(self) -> None:
        # Tk compte les lignes d'affichage après application du wrap réel du widget.
        'Ajuste la hauteur du texte à ses lignes affichées.'
        self.text.update_idletasks()
        try:
            counted = self.text.count("1.0", "end-1c", "displaylines")
            lines = counted[0] if counted else 1
        except (self.tk.TclError, TypeError):
            lines = max(1, self.text.get("1.0", "end-1c").count("\n") + 1)
        self.text.configure(height=max(5, lines))
        self.text.master.update_idletasks()

    def _set_busy(self, busy: bool) -> None:
        'Met à jour les commandes selon l’état de traitement.'
        self._busy = busy
        self.scan_button.configure(state="disabled" if busy else "normal")
        repeat_state = "normal" if self.controller.can_repeat and not busy else "disabled"
        self.repeat_button.configure(state=repeat_state)
        can_repeat_slow = (self.controller.last_action == "tts"
                           and self.controller.last_setup is not None and not busy)
        self.slow_button.configure(state="normal" if can_repeat_slow else "disabled")

    def _start_scan(self) -> None:
        'Lance un scan asynchrone si aucun traitement ne tourne.'
        if self._busy:
            return
        self.controller.scan_service.stop()
        self._status_epoch += 1
        self._set_busy(True)
        scan_message = get_mode_message(MsgKey.SCAN_QR_LECTURE, "fr")
        self._submit_scan_status(ScanStatus(scan_message))
        self._run_background("scan", self.controller.on_scan)

    def _start_repeat(self, slow: bool) -> None:
        'Lance la répétition asynchrone de la dernière action.'
        if self._busy or not self.controller.can_repeat:
            return
        self.controller.scan_service.stop()
        self._status_epoch += 1
        self._set_busy(True)
        self._run_background("repeat", lambda: self.controller.on_repeat(slow))

    def _queue_audio_status(self, status: ScanStatus) -> None:
        """Met le statut du service en file en conservant son propriétaire de scan."""
        self._submit_scan_status(status)

    def _queue_playback_status(self, status: Any) -> None:
        """Transmet à la boucle tkinter les changements d’état du thread de lecture."""
        self._events.put(("mp3_playback", dict(status)))

    def _set_transport_status(self, status: Any) -> None:
        'Actualise l’affichage des commandes audio.'
        visible = bool(status.get("visible", False)) if isinstance(status, dict) else False
        playing = bool(status.get("playing", False)) if isinstance(status, dict) else False
        if visible:
            self._transport_frame.grid()
            image = self._transport_images.get("playing" if playing else "paused")
            if image is not None:
                self._transport_buttons["play"].configure(image=image, text="")
            else:
                self._transport_buttons["play"].configure(
                    image="", text="Ⅱ" if playing else "▶")
        else:
            self._transport_frame.grid_remove()
            # Conserve l’état arrêté même lorsque la rangée est masquée.
            image = self._transport_images.get("paused")
            if image is not None:
                self._transport_buttons["play"].configure(image=image, text="")
            else:
                self._transport_buttons["play"].configure(image="", text="▶")

    def _run_background(self, kind: str, action: Any) -> None:
        'Exécute une action en arrière-plan et transmet son état.'
        epoch = self._status_epoch

        def work() -> None:
            'Exécute l’action puis transmet résultat ou erreur à l’interface.'
            try:
                result = action()
                if isinstance(result, ScanStatus):
                    # MaelScan publie les états de téléchargement et de lecture cloud ;
                    # son retour synchrone vide ne doit pas effacer un statut cloud
                    # déjà en file pour la même requête.
                    cloud_status_owned = (
                        not result.message
                        and getattr(self.controller, "last_action", None) == "cloud"
                    )
                    if not cloud_status_owned:
                        self._submit_scan_status(result, epoch)
            except Exception as exc:
                error_template = get_mode_message(MsgKey.SCAN_ERREUR, "fr")
                generation = getattr(self.controller.scan_service, "current_generation", None)
                self._submit_scan_status(
                    ScanStatus(error_template.format(exc=exc), generation), epoch
                )
            finally:
                self._events.put(("work_done", None))
        threading.Thread(target=work, name=f"MAEL-{kind}", daemon=True).start()

    def _poll_events(self) -> None:
        # Seul ce rappel after() modifie le texte de statut des widgets.
        'Traite les statuts en attente sur la boucle Tk.'
        try:
            while True:
                epoch, status = self._status_events.get_nowait()
                self._consume_scan_status(status, epoch)
        except queue.Empty:
            pass
        try:
            while True:
                kind, value = self._events.get_nowait()
                if kind == "mp3_playback":
                    self._set_transport_status(value)
                elif kind == "work_done":
                    self._set_busy(False)
        except queue.Empty:
            pass
        self.root.after(80, self._poll_events)

    def _on_close(self) -> None:
        """Interrompt l’audio via l’orchestrateur avant de fermer la fenêtre."""
        self.controller.scan_service.stop()
        self.root.destroy()

    def run(self) -> None:
        'Lance la boucle principale Tk.'
        self.root.mainloop()


def main() -> None:
    'Construit le service MAEL Scan et ouvre son interface.'
    from mael_scan import MaelScan
    from mael_scan.tts_player_gtts import GttsPlayer

    MaelGui(MaelController(MaelScan(tts_player=GttsPlayer()))).run()


if __name__ == "__main__":
    main()
