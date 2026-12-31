"""
#############################################################################
#
#   Application "MAEL Gen" - GPL v3
#   Multi-logiciel d'Assistance à l'Enseignement des Langues
#   "Donnez une voix à vos documents pédagogiques"
#
#   Générateur de codes QR dédiè aux applications :
#   - "MAEL Scan" (GPL v3)
#   - "MAEL Phrases" (GPL v3)
#
#############################################################################

        @@@@@@@@@@@@@                                 @@@@@@@@@@@@@
    @@@@@@                                                       @@@@@@
   @@@                                                               @@@
 @@@.                                                                  @@@
 @@                                                                     @@
@@@      @@@@@@@@@@@@@@@@@@@   @@         @@   @@@@@@@@@@@@@@@@@@@      @@@
@@       @@              @@@     @@@   @@@     @@@              @@       @@
@@       @@              @@@     @@@   @@@     @@@              @@       @@
@@       @@   @@@@@@@@   @@@   @@   @@@        @@@   @@@@@@@@   @@       @@
@@       @@   @@@@@@@@   @@@     @@@   @@@@@   @@@   @@@@@@@@   @@       @@
@@       @@   @@@@@@@@   @@@     @@@   @@@@@   @@@   @@@@@@@@   @@       @@
@@       @@   @@@@@@@@   @@@   @@@@@@@@        @@@   @@@@@@@@   @@       @@
         @@              @@@        @@@        @@@              @@
         @@              @@@        @@@        @@@              @@
         @@@@@@@@@@@@@@@@@@@   @@   @@@   @@   @@@@@@@@@@@@@@@@@@@
                               @@@@@@@@@@@
                               @@@@@@@@@@@
                      @@@@@@     @@@      @@   @@@   @@   @@@   @@
         @@   @@@@@@        @@@
         @@   @@@@@@        @@@                    -
         @@@@@   @@@@@   @@@@@@              @  @@%@%@@
         @@@@@              @@@@@          @#####     #%@@
         @@@@@              @@@@@        @@##@#%@@@@@@#####@@-
         @@      @@@  @@@@@@@@@@@      +@###@         #@@@%####@@%
                               @@    @@##@@@@@@@@@@@@@@##%@@@@@@@@
                               @@     @*@@%#%%%@@@@@%%%##%@@@@#@
         @@@@@@@@@@@@@@@@@@@           @##@-@@@%@@@@@@@@@@%##@%
         @@              @@@   @@        @#=#@@----*@@#* =#@@
         @@              @@@   @@         @#           #%@#
@@       @@   @@@@@@@@   @@@               =@%#%%%%@@@@                  @@
@@       @@   @@@@@@@@   @@@                                             @@
@@       @@   @@@@@@@@   @@@                             *               @@
@@       @@   @@@@@@@@   @@@   @@@@ @@@@    @@@@   @@@@@@@ @@@           @@
@@       @@              @@@   @@@@ @*@@   @@ @@   @@@@@@@ -@@           @@
@@       @@              @@@   @@ @@@ @@  @@@@@@@  @@      :@@           @@
@@@      @@@@@@@@@@@@@@@@@@@   @@ @@@ @@ @@@   @@@ @@@@@@@ @@@@@@@      @@@
 @@                                                                     @@
 @@@                                                                   @@@
   @@@                                                               @@@
    @@@@@@                                                       @@@@@@
       @@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@

>>>>> Améliorations prévues <<<<<
- Ajouter un menu : "Mode épeler mot par mot" ?
- Actualiser la doc
- Étudier le cas : "Mode dictée" + link Google Drive
- Ajouter le mode épeler pour EN ES PT
- Corriger le bug de l'accent séparé de la lettre sous LINUX ?
- Étudier les messages Warning
- Faire charger les modules spécifiques à chaque OS une seule fois au début
  du programme en fonction de l'OS détecté.
- Permettre le glisser - déposer du code QR vers l'éditeur externe
- Réparer l'affichage de l'icône "Presse papier vide"
- Ajouter des icônes aux "toplevel"  --> À vérifier !

#############################################################################
#                   Informations pour le développement
#############################################################################

>>>>> Environnement de développement <<<<<

NixOS 26.05
Python 3.13

------------------------------------------------------------------------------
- Pas de module python à installer pour Linux
Sous Linux, MAEL Gen utilise wl-copy sous Wayland (paquet wl-clipboard)
ou xclip sous X11 pour gérer le presse-papier :
    sudo apt install wl-clipboard   # Wayland
    sudo apt install xclip         # X11

- Aide à comprendre la gestion du presse papier :
Pour vider le presse papier pour tester le programme :
installer xsel :
    sudo apt-get install xsel
Puis :
    xsel -c -b
------------------------------------------------------------------------------
"""

###### IMPORTATION DES MODULES ######

import tkinter as tk                     # Conservé pour PhotoImage, IntVar, StringVar, constantes (END, LEFT, ...)
import ttkbootstrap as ttkb              # Widgets et fenêtre thématiques
from ttkbootstrap.dialogs import Messagebox  # Boîtes de dialogue thématiques
from tkinter import filedialog           # Sélecteur de fichiers (pas d'équivalent ttkbootstrap)

import qrcode
from PIL import Image, ImageTk

import re
import os           # Chemins, dossier temporaire et environnement de session
import subprocess   # Pour appeler wl-copy/xclip sans passer par le shell
import sys          # Pour chemin relatif
import shutil       # Pour vérifier la présence de l’outil presse-papier Linux
import webbrowser   # Pour ouvrir MAEL Scan dans le navigateur
import tempfile     # Pour écrire les fichiers temporaires hors du dossier des ressources
import threading    # Pour lancer le traitement PDF dans un thread séparé
import queue        # Pour la communication thread → UI

from pathlib import Path   # Pour la manipulation des chemins PDF

import platform  # Pour détecter l'OS et choisir le module correspondant

# Import de la classe d'obfuscation depuis le fichier externe mael_obfus.py
from mael_obfus import Obfus
from drive_urls import has_source_url, normalize_source_urls


def clean_for_obfusor(text: str) -> str:
    """Nettoie les retours à la ligne avant l'obfuscation."""
    text = re.sub(r"\r\n?", "\n", text)
    return re.sub(r"\n{1,2}|[\t\u2028\u2029]", " ", text)

# Import conditionnel du traitement PDF (peut échouer si les dépendances ne sont pas installées).
# Un flag et un message d'erreur permettent de dégrader proprement l'application au lieu de planter au démarrage.
try:
    from mael_verif_pdf import VerifPdf, ProcessingConfig
    PDF_VERIF_AVAILABLE = True
    PDF_VERIF_ERROR = ""
except ImportError as exc:
    PDF_VERIF_AVAILABLE = False
    PDF_VERIF_ERROR = str(exc)
    VerifPdf = None   # Placeholder pour éviter un NameError si l'entrée de menu est appelée
    ProcessingConfig = None

############## PARAMÈTRES SELON LA VERSION et l'OS #####################
# ---------------------------
# >>>> Nom de la version <<<<
# ---------------------------
# Version construite dynamiquement à partir du nom réel de l'OS détecté.
# On traduit la valeur brute renvoyée par platform.system() en un libellé
# lisible ; si l'OS n'est pas dans le dictionnaire, on affiche la valeur brute.
_qrgen_os_label = {
    "Linux":   "Linux",
    "Darwin":  "macOS",
    "Windows": "Windows",
}.get(platform.system(), platform.system())

qrgen_version = f"- V6.1 pour {_qrgen_os_label}"

# Outil presse-papier Linux choisi une seule fois pour toute la durée du processus.
outil_clip = None
_outil_clip_verifie = False
_session_clip = None
_clip_alert_shown = False


def _detect_linux_clipboard(env=None, which=shutil.which):
    """Retourne (session, outil disponible) selon l'environnement Wayland/X11."""
    env = os.environ if env is None else env
    type_session = env.get("XDG_SESSION_TYPE", "").strip().lower()
    if type_session in ("wayland", "x11"):
        session = type_session
    elif env.get("WAYLAND_DISPLAY"):
        session = "wayland"
    elif env.get("DISPLAY"):
        session = "x11"
    else:
        session = None
    outil = {"wayland": "wl-copy", "x11": "xclip"}.get(session)
    return session, outil if outil and which(outil) else None

# ----------------------------
#     >>>> Couleurs <<<<
# ----------------------------
# Couleurs de référence pour la cohérence avec l'ancien design Tk.
# En ttkbootstrap, les couleurs de fond sont gérées par le thème ;
# ces valeurs servent uniquement pour :
#   - la couleur du texte des labels de mode (label_mode)
#   - la couleur de la bordure du cadre QR (frame_qr)
#   - la couleur des styles personnalisés des boutons (voir plus bas)
coul_interface = "#FFFFFF"
color_mode = {"dicter": "#FF4040", "epeler": "#009900", "lire": "#0066CC", "cacher": "#9933FF"}

# Couleurs de texte pour chaque bouton de mode (fg) et couleur de survol (bg léger)
color_hover = {
    "lire":    "#B3D9FF",   # Bleu clair
    "epeler":  "#B3F0B3",   # Vert clair
    "reserve": "#D9B3FF",   # Violet clair
    "dicter":  "#FFB3B3",   # Rouge clair
}

# -------------------------------
# >>>> Dimensions selon l'OS <<<<
# -------------------------------
geom_horiz = "465x173"        # Pour Linux et OSX
# geom_horiz = "470x190"        # Pour Windows

geom_verti = "270x340"        # Pour Linux et OSX
# geom_verti = "300x390"        # Pour Windows

# Écartement entre le widgets de la taille (en px)
ecart_h = 4    # Disposition vertical sous Linux
ecart_v = 1    # Disposition horizontal sous Linux
# ecart_h = 3    # Disposition vertical sous OSX
# ecart_v = 1    # Disposition horizontal sous OSX
# ecart_h = 4    # Disposition vertical sous Windows
# ecart_v = 5    # Disposition horizontal sous Windows

# Largeur fixe du cadre "frame_lang" (langue / pays / mode / bouton Copier), en pixels
LARGEUR_FRAME_LANG = 45


#################################################################
# >>>>> Dossiers : ressources (lecture) et temporaires (écriture) <<<<<
#################################################################

# Dossier du script (ou du bundle PyInstaller)
if hasattr(sys, '_MEIPASS'):
    BASE_DIR = sys._MEIPASS
else:
    BASE_DIR = os.path.dirname(os.path.abspath(__file__))

# Sous-dossier temporaire dédié à MAEL Gen (créé si absent)
TEMP_DIR = os.path.join(tempfile.gettempdir(), "MAEL_Gen")
os.makedirs(TEMP_DIR, exist_ok=True)

# Chemin du PNG temporaire du QR code (hors dossier des ressources)
QR_TEMP_PATH = os.path.join(TEMP_DIR, "QR_Tempor.png")


#################################################################

global_lang = "fr"          # Conserver la langue en cas de changement de disposition
global_pays = "FRA"
global_errCorr = 3          # qrcode.constants.ERROR_CORRECT_Q

# Comment traiter l'information écrite dans le champ de texte :
global_type = 0             # 0 = langue  /  1 = Borel Maisonny  /  2 = Abécedaire Consigny FR  /  3 = Abécedaire Consigny FR
global_mode = "lire"     # lecture / dictee / epeler
global_balise = ""          # Balise par défaut

# Contenu du widget de saisie, conservé en mémoire lors d'un changement de disposition.
global_text_saisi = ""

# Taille courante du code QR, conservée entre les changements de disposition.
global_size = "150"

# Thème courant ttkbootstrap : "litera" (clair) ou "darkly" (sombre).
# Conservé entre les changements de disposition pour que l'utilisateur
# ne perde pas son choix.
global_theme = "litera"

# Icônes pour lesquelles une variante "mode sombre" existe.
# --> Le suffixe "-W" est inséré avant l'extension du fichier
#     quand le thème courant est "darkly".
#     Toute icône absente de cet ensemble est utilisée telle quelle,
#     quel que soit le thème.
ICONES_AVEC_VARIANTE_SOMBRE = {
    "Copy-20px-QR.png",
    "PP-png-20px.png",
    "PP-str-20px.png",
    "PP-vid-20px.png",
}

# Instance unique de la classe d'obfuscation (aucun état d'instance : un singleton suffit)
obfusor = Obfus()


# ================================================================= #
#   Aides indépendantes de l’interface                               #
# ================================================================= #

class _QWriter:
    """Adaptateur de sortie texte vers une file de messages."""

    def __init__(self, output_queue):
        'Associe le flux de texte à la file de messages.'
        self._output_queue = output_queue

    def write(self, text):
        'Envoie le texte écrit dans la file.'
        if text:
            self._output_queue.put(text)

    def flush(self):
        'Respecte l’interface de flux sans opération supplémentaire.'
        pass


class _ProgressWindow:
    """Fenêtre réutilisable de progression; les widgets Tk sont actualisés par Tk."""

    def __init__(self, root, title, header):
        'Construit la fenêtre modale de progression.'
        self.window = ttkb.Toplevel(root)
        self.window.title(title)
        self.window.attributes('-topmost', 1)
        self.window.geometry("780x500")
        self.window.resizable(True, True)
        self.window.transient(root)
        self.window.grab_set()

        ttkb.Label(
            self.window, text=header, font=("Arial", 11, "bold")
        ).pack(pady=(10, 5))

        log_frame = ttkb.Frame(self.window)
        log_frame.pack(fill="both", expand=True, padx=10, pady=5)
        self.log_text = ttkb.Text(
            log_frame, font=("Courier", 9), wrap="word", height=20
        )
        self.log_text.pack(side="left", fill="both", expand=True)
        scroll = ttkb.Scrollbar(log_frame, command=self.log_text.yview)
        scroll.pack(side="right", fill="y")
        self.log_text.config(yscrollcommand=scroll.set)

        self.status = ttkb.Label(
            self.window, text="Traitement en cours...",
            font=("Arial", 10, "italic"), bootstyle="info",
        )
        self.status.pack(pady=(0, 5))
        self.close_btn = ttkb.Button(
            self.window, text="Fermer", bootstyle="secondary",
            state="disabled", width=12,
        )
        self.close_btn.pack(pady=(0, 10))

        self._messages = queue.Queue()
        self._done = False
        self._old_stdout = None
        self._stdout_writer = None
        self.window.protocol("WM_DELETE_WINDOW", self._on_close)

    def start(self, worker, success_status, capture_stdout=False,
              on_success=None, on_error=None):
        """Exécute worker(emit) sur un thread et consomme sa sortie sur le thread Tk."""
        if capture_stdout:
            self._old_stdout = sys.stdout
            self._stdout_writer = _QWriter(self._messages)
            sys.stdout = self._stdout_writer

        def run_worker():
            'Exécute le traitement et transmet son résultat ou son erreur.'
            try:
                result = worker(self._messages.put)
                self._messages.put(("__PROGRESS_DONE__", True, result, None))
            except Exception as exc:
                self._messages.put(f"\n[ERREUR] {exc}\n")
                self._messages.put(("__PROGRESS_DONE__", False, None, str(exc)))

        threading.Thread(target=run_worker, daemon=True).start()
        self.window.after(100, lambda: self._poll(success_status, on_success, on_error))

    def _poll(self, success_status, on_success, on_error):
        'Récupère les messages du traitement et actualise la fenêtre.'
        completed = None
        try:
            while True:
                message = self._messages.get_nowait()
                if isinstance(message, tuple) and message[:1] == ("__PROGRESS_DONE__",):
                    completed = message
                else:
                    self.log_text.insert(tk.END, message)
        except queue.Empty:
            pass
        self.log_text.see(tk.END)

        if completed is None:
            self.window.after(100, lambda: self._poll(success_status, on_success, on_error))
            return

        _, success, result, error = completed
        if self._stdout_writer is not None and sys.stdout is self._stdout_writer:
            sys.stdout = self._old_stdout

        if success:
            text = success_status(result) if callable(success_status) else success_status
            self.status.config(text=text, bootstyle="success")
            if on_success is not None:
                on_success(result)
        else:
            self.status.config(text=f"Erreur : {error}", bootstyle="danger")
            if on_error is not None:
                on_error(error)

        self._done = True
        self.close_btn.config(state="normal", command=self.window.destroy)
        self.window.grab_release()

    def _on_close(self):
        'Ferme la fenêtre si le traitement est terminé.'
        if self._done:
            if self._stdout_writer is not None and sys.stdout is self._stdout_writer:
                sys.stdout = self._old_stdout
            self.window.destroy()
        else:
            Messagebox.show_info(
                "Veuillez attendre la fin du traitement avant de fermer "
                "cette fenêtre.",
                "Traitement en cours", parent=self.window,
            )



# ================================================================= #
#   Styles personnalisés ttkbootstrap pour les boutons de mode       #
# ================================================================= #
# On définit quatre styles de bouton "TButton" personnalisés, un par
# mode, avec une couleur de texte et une couleur de survol cohérentes
# avec l'ancien design Tk. ttkbootstrap gère nativement les états
# "active" (survol) via style.map(), ce qui remplace avantageusement
# l'ancien bind_hover() manuel.
#
# Le fond du bouton est lu dynamiquement depuis le thème courant
# (style.colors.bg), afin de rester cohérent lorsqu'on bascule entre
# thème clair et thème sombre.

def _install_custom_button_styles(style):
    """
    Installe les styles personnalisés pour les 4 boutons de mode
    (L / E / C / D) sur l'objet Style ttkbootstrap fourni.

    Chaque style conserve la couleur de texte de son mode, adopte le
    fond du thème courant et passe à une teinte claire au survol, en
    cohérence avec color_hover.
    """
    # Fond du thème courant : blanc cassé en clair, sombre en sombre.
    bg = style.colors.bg

    # (couleur de texte, couleur de survol, couleur de bordure)
    styles = {
        "Lecture": ("#0066CC", color_hover["lire"],   "#0066CC"),
        "Epeler":  ("#009900", color_hover["epeler"], "#009900"),
        "Reserve": ("#9933FF", color_hover["reserve"],"#9933FF"),
        "Dicter":  ("#FF4040", color_hover["dicter"], "#FF4040"),
    }

    for name, (fg, hover_bg, bordercolor) in styles.items():
        style_name = f"{name}.TButton"
        style.configure(
            style_name,
            foreground=fg,
            background=bg,
            bordercolor=bordercolor,
            focuscolor=bordercolor,
            lightcolor=bg,
            darkcolor=bg,
        )
        # États du bouton : normal (fond du thème, texte coloré) et
        # survol/actif (fond teinté, texte coloré).
        style.map(
            style_name,
            background=[("active", hover_bg), ("!active", bg)],
            foreground=[("active", fg),       ("!active", fg)],
        )


# ================================================================= #
#   Couleurs du widget de saisie selon le thème                      #
# ================================================================= #
# Le fond du widget "text_saisi" doit suivre le thème (clair → fond
# clair, sombre → fond sombre). La couleur du texte est choisie pour
# rester lisible sur ce fond : bleu foncé en clair, bleu clair en
# sombre.
#
# La fonction ci-dessous est appelée à la création de la fenêtre et à
# chaque basculement de thème. Elle renvoie un tuple (bg, fg).

def _get_text_saisi_colors(style):
    """
    Retourne les couleurs (bg, fg) à appliquer au widget de saisie
    selon le thème courant.
    """
    # Couleur de fond des champs de saisie du thème courant.
    # ttkbootstrap expose inputbg pour ce cas précis ; si l'attribut
    # n'est pas disponible, on retombe sur le fond général.
    colors = style.colors
    try:
        bg = colors.inputbg
    except AttributeError:
        bg = colors.bg

    # Couleur du texte : bleu foncé en thème clair, bleu clair en sombre.
    fg = "blue" if global_theme == "litera" else "#B3D9FF"

    return bg, fg


# Mettre toute l'application dans une fonction pour pouvoir la relancer avec le paramètre vertical "v" ou horizontal "h"
# Il doit exister un moyen avec des class, mais je dois étudier pour comprendre ça à fond

def application(disp):

    ###### FENETRE PRINCIPALE ######

    # ttkbootstrap : fenêtre principale thématique.
    # Le thème est choisi dynamiquement depuis global_theme, de manière
    # à ce que le choix "clair / sombre" de l'utilisateur survive à un
    # changement de disposition (qui détruit et recrée la fenêtre).
    'Construit la fenêtre principale et ses commandes MAEL Gen.'
    root = ttkb.Window(themename=global_theme)

    # Choisir l'outil Linux au premier lancement seulement. XDG_SESSION_TYPE
    # est prioritaire; les variables d'affichage servent de repli.
    global outil_clip, _outil_clip_verifie, _session_clip, _clip_alert_shown
    if platform.system() == "Linux" and not _outil_clip_verifie:
        _session_clip, outil_clip = _detect_linux_clipboard()
        _outil_clip_verifie = True
        print(f"Session Linux : {_session_clip or 'inconnue'} ; outil presse-papier : {outil_clip or 'aucun'}")
    linux_copie_indisponible = platform.system() == "Linux" and outil_clip is None

    # Installer les styles personnalisés pour les boutons de mode.
    # À faire une fois la Window créée, avant toute création de widget.
    _install_custom_button_styles(root.style)

    # Couleurs du widget de saisie, adaptées au thème courant.
    # Ces variables sont lues par qr_actu() pour restaurer l'état normal
    # après une alerte visuelle (par exemple un collage de PNG).
    TEXT_SAISI_BG, TEXT_SAISI_FG = _get_text_saisi_colors(root.style)

    id_boucle = None            # Déclarer id_boucle comme variable locale
    id_debounce = None          # Déclarer id_debounce pour le debounce du champ de texte
    qr_deja_genere = False      # Drapeau : aucun QR n'a encore été généré au démarrage

    root['padx'] = 5  # Marge horizontale de 20 pixels
    root['pady'] = 5  # Marge verticale de 10 pixels
    root.title(f"MAEL Gen {qrgen_version}")
    root.attributes('-topmost', True)  # Maintenir la fenêtre toujours au dessus

    root.resizable(width=False, height=False)

    if disp == "h":
        global ecart_h
        ecart = ecart_h

    if disp == "v":
        global ecart_v
        ecart = ecart_v

    ###### FONCTIONS ET VARIABLES ######

    # Variable glogale pour recevoir la taille du code QR
    new_size_var = tk.IntVar()  # Créez une variable IntVar
    new_size_var.set(100)  # Définissez la valeur initiale

    # Création de la fonction pour rendre locale la recherche des fichiers sons (Nécessaire pour le paquet exécutable)
    # --> Pointe désormais vers le dossier du script, pas le cwd.
    def resourcePath(relativePath):
        'Résout le chemin d’une ressource de l’application.'
        return os.path.join(BASE_DIR, relativePath)

    # Sélection d'icône selon le thème courant.
    # --> Pour les icônes listées dans ICONES_AVEC_VARIANTE_SOMBRE,
    #     on insère le suffixe "-W" avant l'extension en mode sombre.
    #     Exemple : "PP-vid-20px.png" → "PP-vid-20px-W.png".
    def icon_path(base_name):
        """
        Retourne le chemin absolu de l'icône demandée, en tenant compte
        du thème courant :
          - thème clair : nom d'origine,
          - thème sombre : nom avec suffixe "-W" (si la variante existe).
        """
        if global_theme == "darkly" and base_name in ICONES_AVEC_VARIANTE_SOMBRE:
            name, ext = os.path.splitext(base_name)
            return resourcePath(f"assets/{name}-W{ext}")
        return resourcePath(f"assets/{base_name}")

    # Chemin des fichiers temporaires (hors dossier des ressources)
    def tempPath(filename):
        'Résout le chemin d’un fichier temporaire.'
        return os.path.join(TEMP_DIR, filename)

    # Ajout d'une icône de l'application
    root.iconphoto(True, tk.PhotoImage(file=resourcePath('assets/icon.png')))

    # --------   Gestion de la robustesse des code QR (Niveau de correction)   --------#

    # Fonction pour actualiser le texte d'un menu avec un nouveau texte
    def clicked(menu, index, new_text):
        'Met à jour le libellé d’une entrée de menu.'
        menu.entryconfigure(index, label=new_text)

    # 4 fonctions changeant la robustesse des codes RQ et actualisant les menus en conséquence
    def Robust_Bas():
        'Choisit la correction QR faible et actualise le code.'
        global global_errCorr
        ec = 1  # qrcode.constants.ERROR_CORRECT_L
        qr_actu(None, ec,
                1)  # Actualiser le code QR si changement de langue - "None" nécessaire parce que la fonction n'est pas appelée par un événement ?
        global_errCorr = ec
        clicked(menuRobust, 0, "*  7% : moins robuste - mois grand")
        clicked(menuRobust, 1, "  15%")
        clicked(menuRobust, 2, "  25%")
        clicked(menuRobust, 3, "  30% : plus robuste - plus grand")

    def Robust_Moy():
        'Choisit la correction QR moyenne et actualise le code.'
        global global_errCorr
        ec = 0  # qrcode.constants.ERROR_CORRECT_M
        qr_actu(None, ec, 1)
        global_errCorr = ec
        clicked(menuRobust, 0, "   7% : moins robuste - mois grand")
        clicked(menuRobust, 1, "* 15%")
        clicked(menuRobust, 2, "  25%")
        clicked(menuRobust, 3, "  30% : plus robuste - plus grand")

    def Robust_Qua():
        'Choisit la correction QR élevée et actualise le code.'
        global global_errCorr
        ec = 3  # qrcode.constants.ERROR_CORRECT_Q
        qr_actu(None, ec, 1)
        global_errCorr = ec
        clicked(menuRobust, 0, "   7% : moins robuste - mois grand")
        clicked(menuRobust, 1, "  15%")
        clicked(menuRobust, 2, "* 25%")
        clicked(menuRobust, 3, "  30% : plus robuste - plus grand")

    def Robust_Haut():
        'Choisit la correction QR maximale et actualise le code.'
        global global_errCorr
        ec = 2  # qrcode.constants.ERROR_CORRECT_H
        qr_actu(None, ec, 1)
        global_errCorr = ec
        clicked(menuRobust, 0, "   7% : moins robuste - mois grand")
        clicked(menuRobust, 1, "  15%")
        clicked(menuRobust, 2, "  25%")
        clicked(menuRobust, 3, "* 30% : plus robuste - plus grand")

    # --------   Création d'une fonction créant le code QR   --------#
    # "ec" --> variable locale de "error_correction"
    # copy --> 0 = ne copie pas le code QR dans le presse papier / 1 = copie-le
    def qr_actu(event, ec, copy):

        'Régénère le QR selon le texte et les options courants.'
        nonlocal qr_deja_genere

        # Réinitialiser la couleur du fond et la couleur du texte du widget "text_saisi"
        # --> On restaure les couleurs adaptées au thème courant, pas un blanc codé en dur.
        #     C'est ce qui évite que la zone de texte redevienne blanche à chaque frappe
        #     lorsqu'on est en thème sombre.
        text_saisi.configure(bg=TEXT_SAISI_BG, fg=TEXT_SAISI_FG)

        # Actualiser le fond de cadre du code QR (bordure visible autour du code QR)
        frame_qr.config(background=color_mode[global_mode])

        # Création et initialisation de l'objet qrcode.QRCode()
        qr = qrcode.QRCode(
            version=None,
            error_correction=ec,
            box_size=5,
            border=1
        )

        # --------   Création de la balise   --------#

        # Liste des exceptions : balises longues non réductibles = alternatives aux pays par défaut pour MIT app inventor
        except_list = ["<enAUS>", "<enIND>", "<enUSA>", "<esESP>", "<frCAN>", "<nlBEL>", "<ptPRT>"]

        # Création des balises longues
        balise_longue = "<" + langue.get() + pays.get() + ">"

        # --------   Vérification que ce n'est pas un .png qui est collé   --------#

        text_colle = text_saisi.get("1.0", tk.END).strip()

        # Si le texte commence par la séquence hexdécimale d'un .png, vide le Widget "text_saisi"
        if "0x89 0x50" in text_colle:
            text_colle = ""
            text_saisi.delete("1.0", tk.END)
            text_saisi.configure(bg="#ffd4d4", fg="red")
            text_saisi.insert("1.0", "Vous collez autre chose que du texte.")

        # Fonction qui modifie les URL pour les rendre compatibles avec MAEL
        def adapt_url():
            'Normalise les liens cloud reconnus dans le texte.'
            nonlocal text_colle
            # Normalise les liens cloud reconnus selon les règles communes.
            text_colle = normalize_source_urls(text_colle)

         # Création d'une fonction pour créer la balise courte à partir de la balise longue.
        def compres_balise(bl):
            'Détermine le suffixe de mode à ajouter au contenu QR.'
            global global_balise

            if global_type == 0:
                if bl in except_list:
                    if has_source_url(text_colle):
                        balise = ""
                    else:
                        balise = balise_longue
                elif bl == "<frFRA>":
                    if len(text_colle) < 4:
                        balise = "<fr>"
                    else:
                        balise = ""
                elif has_source_url(text_colle):
                    balise = ""
                else:
                    balise = "<" + langue.get() + ">"

            if global_type == 1:
                if has_source_url(text_colle):
                    balise = ""
                else:
                    balise = "-bm-"

            if global_type == 2:
                if has_source_url(text_colle):
                    balise = ""
                else:
                    balise = "*fr*"

            if global_type == 3:
                if has_source_url(text_colle):
                    balise = ""
                else:
                    balise = "*es*"

            global_balise = balise
            return balise

        balise_courte = compres_balise(balise_longue)

        # --------   Création du texte qui sera mis dans le code QR   --------#

        adapt_url()
        # Les données cloud canoniques (Drive ou La Suite) doivent rester des identifiants seuls ;
        # Les URL incluses dans un texte gardent le suffixe de mode habituel.
        is_cloud_payload = text_colle.startswith(("/gd/", "/ls/"))

        text = balise_courte + text_colle

        # Ajouter la balise de fin pour le mode "Dictée" ou "Èpeler"
        if not is_cloud_payload:
            if global_mode == "dicter":
                text = text + "#d"
            if global_mode == "epeler":
                text = text + "#e"
            if global_mode == "cacher":
                text = text + "#c"

        # Obfusquer le texte à mettre dans le code QR (remplace l'ancienne fonction encrypt())
        text = obfusor.enobfus(clean_for_obfusor(text))

        qr.add_data(text)
        qr.make(fit=True)

        img = qr.make_image(fill_color="black", back_color="white")

        # --------   Redimensionnement de l'objet qr   --------#

        nonlocal new_size_var

        try:
            int(entry_size.get())
        except ValueError:
            new_size_var.set(150)
            entry_size.delete(0, tk.END)
            entry_size.insert(0, str(new_size_var.get()))

        new_size_var.set(int(entry_size.get()))

        if new_size_var.get() > 150:
            new_size_var.set(150)
        if new_size_var.get() < 50:
            new_size_var.set(50)

        entry_size.delete(0, tk.END)
        entry_size.insert(0, str(new_size_var.get()))

        resized_img = img.resize((new_size_var.get(), new_size_var.get()))

        # --------   Création / affichage du fichier PNG   --------#

        resized_img.save(tempPath("QR_Tempor.png"))

        fond_qr = Image.open(tempPath("QR_Tempor.png"))
        fond_qr = fond_qr.convert('RGBA')
        logo_a_sup = Image.open(resourcePath('assets/Bouche.png'))

        h_sup = round(new_size_var.get() / 6)
        l_sup = round(new_size_var.get() * 1.5 / 6)

        logo_a_sup = logo_a_sup.resize((l_sup, h_sup))

        x = round((new_size_var.get() - l_sup) / 2)
        y = round((new_size_var.get() - h_sup) / 2)

        fond_qr.paste(logo_a_sup, (x, y), logo_a_sup)
        fond_qr.save(tempPath("QR_Tempor.png"))

        mod_indic = Image.new('RGBA', (5, 5), color_mode[global_mode])

        pos = int(fond_qr.size[0] - 5)

        fond_qr.paste(mod_indic, (pos, pos), mod_indic)
        fond_qr.save(tempPath("QR_Tempor.png"))

        img_code = ImageTk.PhotoImage(Image.open(tempPath("QR_Tempor.png")))
        label_qr.configure(image=img_code)
        label_qr.image = img_code

        # Le QR existe maintenant : activer le bouton "Copier"
        if not qr_deja_genere:
            qr_deja_genere = True
            if not linux_copie_indisponible:
                button_copy.config(state="normal")

        if copy == 1 and not linux_copie_indisponible:
            copie_png(tempPath("QR_Tempor.png"))

    # --------   Fonction copiant l'image dans le presse papier   --------#

    def copie_png(image_path):
        'Copie l’image QR dans le presse-papiers.'
        if platform.system() == 'Windows':

            try:
                from io import BytesIO
                import win32clipboard
            except ImportError:
                Messagebox.show_error(
                    "Le module 'pywin32' est requis pour copier le code QR "
                    "dans le presse-papier sous Windows.\n\n"
                    "Installez-le avec la commande :\n"
                    "    pip install pywin32",
                    "Module manquant",
                    parent=root,
                )
                return

            def send_to_clipboard(clip_type, data):
                'Copie l’image au presse-papiers.'
                win32clipboard.OpenClipboard()
                win32clipboard.EmptyClipboard()
                win32clipboard.SetClipboardData(clip_type, data)
                win32clipboard.CloseClipboard()

            filepath = tempPath("QR_Tempor.png")
            image = Image.open(filepath)

            output = BytesIO()
            image.convert("RGB").save(output, "BMP")
            data = output.getvalue()[14:]
            output.close()

            send_to_clipboard(win32clipboard.CF_DIB, data)

            actu_icon_mem("png")

        elif platform.system() == 'Darwin':

            try:
                from AppKit import NSPasteboard, NSPasteboardTypePNG, NSImage
                from io import BytesIO
            except ImportError:
                Messagebox.show_error(
                    "Le module 'PyObjC' (AppKit) est requis pour copier le code QR "
                    "dans le presse-papier sous macOS.\n\n"
                    "Installez-le avec la commande :\n"
                    "    pip install PyObjC",
                    "Module manquant",
                    parent=root,
                )
                return

            image_path = QR_TEMP_PATH
            image = Image.open(image_path)

            with BytesIO() as buffer:
                image.save(buffer, format='PNG')
                img_data = buffer.getvalue()

            ns_image = NSImage.alloc().initWithData_(img_data)

            pasteboard = NSPasteboard.generalPasteboard()
            pasteboard.clearContents()
            pasteboard.setData_forType_(ns_image.TIFFRepresentation(), NSPasteboardTypePNG)

        elif platform.system() == 'Linux':

            image_path = str(image_path)
            if linux_copie_indisponible:
                return

            try:
                if outil_clip == "wl-copy":
                    commande = ["wl-copy", "--type", "image/png"]
                else:
                    commande = ["xclip", "-selection", "clipboard", "-t", "image/png", "-i"]
                with open(image_path, "rb") as image_file:
                    subprocess.run(
                        commande, stdin=image_file, check=True, timeout=5,
                    )
                print(f"Copie réussie avec {outil_clip}")
                actu_icon_mem("png")
            except (subprocess.CalledProcessError, subprocess.TimeoutExpired,
                    FileNotFoundError, OSError) as err:
                Messagebox.show_error(
                    f"La copie du code QR dans le presse-papier a échoué :\n{err}",
                    f"Erreur {outil_clip or 'presse-papier'}",
                    parent=root,
                )

        else:
            Messagebox.show_error(
                f"La copie du code QR dans le presse-papier n'est pas "
                f"prise en charge sur ce système : {platform.system()}.",
                "OS non pris en charge",
                parent=root,
            )

    # ------ Fonction servant à extraire les codes "langue" et "pays" depuis le nom du menu ------#

    # Variables pour recevoir la langue et le pays choisis.
    langue = tk.StringVar()
    langue.set(global_lang)
    pays = tk.StringVar()
    pays.set(global_pays)

    # Fonction qui extrait du nom du menu le code du pays et le code de la langue
    def extract_lang_pays(name):
        'Met à jour les codes de langue et de pays sélectionnés.'
        langue.set(name[len(name) - 6] + name[len(name) - 5])
        global global_lang
        global_lang = langue.get()

        pays.set(name[len(name) - 3] + name[len(name) - 2] + name[len(name) - 1])
        global global_pays
        global_pays = pays.get()

        global global_type
        global_type = 0

        global global_errCorr
        qr_actu(None, global_errCorr, 1)

    # Fonction qui place -bm- devant le son de la liste Borel Maisonny
    def borel_Maisonny():
        'Sélectionne le mode Borel-Maisonny en français.'
        print("borel_Maisonny")

        langue.set("bm")
        global global_lang
        global_lang = "bm"

        pays.set("FR")
        global global_pays
        global_pays = "FR"

        global global_type
        global_type = 1

        global global_errCorr
        qr_actu(None, global_errCorr, 1)

    # Fonction qui place *fr* devant les lettres et mots de l'abécedaire de Albane Consigny
    def abeced_Consigny_fr():
        'Sélectionne l’abécédaire Consigny français.'
        print("Abécédaire Consigny FR")

        langue.set("ac")
        global global_lang
        global_lang = "ac"

        pays.set("FR")
        global global_pays
        global_pays = "FR"

        global global_type
        global_type = 2

        global global_errCorr
        qr_actu(None, global_errCorr, 1)

    # Fonction qui place *es* devant les lettres et mots de l'abécedaire de Albane Consigny
    def abeced_Consigny_es():
        'Sélectionne l’abécédaire Consigny espagnol.'
        print("Abécédaire Consigny ES")

        langue.set("ac")
        global global_lang
        global_lang = "ac"

        pays.set("ES")
        global global_pays
        global_pays = "ES"

        global global_type
        global_type = 3

        global global_errCorr
        qr_actu(None, global_errCorr, 1)

    # ================================================================ #
    #   Fonctions liées au menu "Vérification" (traitement PDF)        #
    # ================================================================ #

    def _launch_pdf_processing(input_pdf, output_pdf):
        """Lance la vérification dans la fenêtre de progression partagée."""
        prog = _ProgressWindow(
            root,
            "Vérification PDF - Traitement en cours",
            f"Traitement de : {Path(input_pdf).name}",
        )

        def worker(_emit):
            'Traite le PDF source et renvoie le chemin du résultat.'
            VerifPdf(ProcessingConfig(dpi=250, fallback_dpi=400, verbose=True)).run(
                input_pdf, output_pdf
            )
            return output_pdf

        def show_success(_result):
            'Affiche la confirmation de création du PDF.'
            Messagebox.show_info(
                f"Le PDF annoté a été généré :\n\n{output_pdf}",
                "Traitement terminé", parent=prog.window,
            )

        def show_error(error):
            'Affiche l’erreur de traitement du PDF.'
            Messagebox.show_error(
                f"Une erreur est survenue :\n\n{error}",
                "Erreur de traitement", parent=prog.window,
            )

        prog.start(
            worker,
            lambda _result: f"Terminé - PDF écrit : {output_pdf}",
            capture_stdout=True,
            on_success=show_success,
            on_error=show_error,
        )

    def verif_pdf():
        """
        Callback du menu Outils → Vérification.
        """
        if not PDF_VERIF_AVAILABLE:
            Messagebox.show_error(
                "Impossible d'importer MAEL_Verif_PDF.\n\n"
                f"Erreur : {PDF_VERIF_ERROR}\n\n"
                "Vérifiez que toutes les dépendances sont installées "
                "(cv2, numpy, zxingcpp, fpdf2, pypdf, pypdfium2).",
                "Dépendances manquantes",
                parent=root,
            )
            return

        root.attributes('-topmost', 0)
        input_pdf = filedialog.askopenfilename(
            parent=root,
            title="Sélectionner le PDF à vérifier",
            filetypes=[("Fichiers PDF", "*.pdf"), ("Tous les fichiers", "*.*")],
        )
        root.attributes('-topmost', 1)

        if not input_pdf:
            return

        input_path = Path(input_pdf)
        # Écrit directement à côté de la source, sans demander de destination.
        # En cas de collision, ajoute un numéro pour ne pas écraser un résultat.
        output_pdf = input_path.with_name(f"{input_path.stem}_annotated.pdf")
        suffix = 1
        while output_pdf.exists():
            output_pdf = input_path.with_name(
                f"{input_path.stem}_annotated_{suffix}.pdf"
            )
            suffix += 1

        _launch_pdf_processing(input_pdf, output_pdf)

    def pdf2app():
        """Sélectionne un PDF puis affiche la sortie de mael_pdf2app.py."""
        root.attributes('-topmost', 0)
        input_pdf = filedialog.askopenfilename(
            parent=root,
            title="Sélectionner le PDF à convertir en application",
            filetypes=[("Fichiers PDF", "*.pdf"), ("Tous les fichiers", "*.*")],
        )
        root.attributes('-topmost', 1)

        if not input_pdf:
            return

        # Garder le cwd du projet pour les imports et chemins relatifs du CLI.
        project_dir = Path(BASE_DIR).resolve()
        script_path = project_dir / "mael_pdf2app.py"
        if not script_path.is_file():
            Messagebox.show_error(
                f"Impossible de trouver le script :\n{script_path}",
                "Script introuvable", parent=root,
            )
            return

        output_html = Path(input_pdf).with_suffix(".html")
        prog = _ProgressWindow(
            root,
            "PDF2App - Création en cours",
            f"Conversion de : {Path(input_pdf).name}",
        )

        def worker(emit):
            # Le subprocess ne touche jamais aux widgets Tk. stdout/stderr combinés
            # sont lus ici, puis acheminés vers la fenêtre par la file d’attente sûre entre threads.
            'Convertit le PDF sélectionné en lecteur HTML autonome.'
            process = subprocess.Popen(
                [sys.executable, "-u", str(script_path), input_pdf],
                cwd=str(project_dir),
                stdout=subprocess.PIPE,
                stderr=subprocess.STDOUT,
                text=True,
                encoding="utf-8",
                errors="replace",
                bufsize=1,
            )
            assert process.stdout is not None
            for line in process.stdout:
                emit(line)
            return_code = process.wait()
            if return_code != 0:
                raise RuntimeError(
                    f"mael_pdf2app.py s'est terminé avec le code {return_code}."
                )
            return output_html

        prog.start(
            worker,
            lambda html_path: f"Terminé - Lecteur HTML créé : {html_path}",
        )

    ###### WIDGETS ######

    # ---------   Création de l'interface   ---------#

    # Cadre des champs et boutons
    frame_input = ttkb.Frame(root)
    # Cadre réservé au code QR
    # --> tk.Frame conservé : nécessite un changement dynamique de fond
    #     selon le mode, ce que les widgets ttk ne permettent pas
    #     simplement. Le contraste visuel reste minime.
    frame_qr = tk.Frame(root, background=color_mode[global_mode], bd=4, relief="sunken")

    # Méthode grid() qui dépend de la disposition choisie
    def disp_horiz():
        'Dispose la saisie et l’aperçu QR côte à côte.'
        root.geometry(geom_horiz)
        frame_input.grid(row=0, column=0, sticky="nsew", padx=2, pady=0)
        frame_qr.grid(row=0, column=1, padx=2, pady=2)
        root.rowconfigure(0, weight=1, minsize=155)
        root.columnconfigure(1, weight=1, minsize=155)

    def disp_vertic():
        'Dispose la saisie au-dessus de l’aperçu QR.'
        root.geometry(geom_verti)
        frame_input.grid(row=0, column=0, sticky="nsew", padx=2, pady=0)
        frame_qr.grid(row=1, column=0, padx=2, pady=2)
        root.rowconfigure(1, weight=1, minsize=155)
        root.columnconfigure(0, weight=1, minsize=155)

    if disp == "h":
        disp_horiz()
    if disp == "v":
        disp_vertic()

    # Création des frame secondaires
    frame_text = ttkb.Frame(frame_input)
    frame_settings = ttkb.Frame(frame_input)

    frame_text.pack(expand=True, fill="both", ipadx=5, ipady=0, pady=0)
    frame_settings.pack(expand=True, fill="both", ipadx=5, ipady=0)

    # frame_lang : largeur fixe (voir LARGEUR_FRAME_LANG en haut du fichier)
    frame_lang = ttkb.Frame(frame_text, width=LARGEUR_FRAME_LANG)
    frame_data = ttkb.Frame(frame_text)

    # Empêche frame_lang d'ajuster sa largeur à son contenu : il garde la largeur fixée.
    frame_lang.pack_propagate(False)

    frame_lang.pack(expand=False, fill="y", ipadx=0, ipady=0, pady=0, side=tk.LEFT)
    frame_data.pack(expand=True, fill="both", ipadx=0, ipady=0, pady=0, side=tk.LEFT)

    # Création de la barre des menu
    menuBar = ttkb.Menu(root)

    # ---------   Création fenêtre "toplevel" - Aide   ---------#

    def toplevel_aide():
        'Affiche la fenêtre d’aide.'
        toplevel = ttkb.Toplevel(root)
        toplevel.title(f"Aide pour MAEL Gen {qrgen_version}")
        toplevel.attributes('-topmost', 1)
        toplevel.resizable(width=False, height=False)

        toplevel.iconphoto(False, tk.PhotoImage(file=resourcePath('assets/icon.png')))

        frame_Image = ttkb.Frame(toplevel, padding=20)
        frame_Image.grid(row=0, column=0, sticky="nsew", padx=2, pady=2)

        restrictions_label = ttkb.Label(
            frame_Image,
            text="Restrictions :"
                 + "\n- MAEL ne peut pas encore prononcer seuls, les mots formés du son d'une seule voyelle."
                 + "\nExemples : 'haut', 'ou', 'eau', 'un', 'on', 'haie', 'es', 'est'..."
                 + "\nCes mots doivent être accompagnés d'un contexte ou d'un déterminant."
                 + "\nPour prononcer des voyelles seules, utilisez les 'Sons Borel-Maisonny'"
                 + "\nMenu : Langues > Spécial > Sons Borel-Maisonny",
            font=("Arial", 10),
            justify="left",
        )
        restrictions_label.pack(side="bottom", pady=5)

        img_png = ImageTk.PhotoImage(Image.open(resourcePath("assets/Aide-V4.png")))
        image_aide = ttkb.Label(frame_Image, image=img_png)
        image_aide.image = img_png
        image_aide.pack(side="bottom", fill="both", expand=True)

        if platform.system() == 'Linux':
            install_xclip = ttkb.Label(
                frame_Image,
                text="Sous Wayland : sudo apt install wl-clipboard (wl-copy). Sous X11 : sudo apt install xclip.",
                font=("Arial", 11),
                bootstyle="warning",
            )
            install_xclip.pack(side="bottom", fill="both", pady=5)

    # ---------   Création fenêtre "toplevel" - Informations   ---------#

    def toplevel_info():
        'Affiche les informations sur l’application.'
        toplevel = ttkb.Toplevel(root)
        toplevel.title(f"À propos de MAEL Gen {qrgen_version}")
        toplevel.attributes('-topmost', 1)
        toplevel.resizable(width=False, height=False)

        toplevel.iconphoto(False, tk.PhotoImage(file=resourcePath('assets/icon.png')))

        frame_Image = ttkb.Frame(toplevel, padding=20)
        frame_Texte = ttkb.Frame(toplevel, padding=20)
        frame_Licence = ttkb.Frame(toplevel, padding=3)

        frame_Image.grid(row=0, column=0, sticky="nsew", padx=2, pady=2)
        frame_Texte.grid(row=0, column=1, sticky="nsew", padx=2, pady=2)
        frame_Licence.grid(row=1, column=0, sticky="nsew", padx=2, pady=2)

        img_text = ImageTk.PhotoImage(Image.open(resourcePath("assets/Infos-450px.png")))
        interf_MAELScan = ttkb.Label(frame_Image, image=img_text)
        interf_MAELScan.image = img_text
        interf_MAELScan.pack(side="left", fill="both", expand=True)

        img_screenShot = ImageTk.PhotoImage(Image.open(resourcePath("assets/Interface_MAEL_Scan_450px.png")))
        interf_MAELScan2 = ttkb.Label(frame_Image, image=img_screenShot)
        interf_MAELScan2.image = img_screenShot
        interf_MAELScan2.pack(side="left", fill="both", expand=True)

        licence_label = ttkb.Label(
            frame_Licence,
            text="Logiciel sous licence GNU GPL v3",
            font=("Arial", 11),
            anchor="center",
        )
        licence_label.pack(side="bottom", fill="both", pady=0)

    # ---------   Création fenêtre "toplevel" - Borel-Maisonny   ---------#

    def toplevel_BM():
        'Affiche les sons Borel-Maisonny.'
        toplevel = ttkb.Toplevel(root)
        toplevel.title(f"Sons Borel-Maisonny - MAEL Gen {qrgen_version}")
        toplevel.attributes('-topmost', 1)
        toplevel.resizable(width=False, height=False)

        toplevel.iconphoto(False, tk.PhotoImage(file=resourcePath('assets/icon.png')))

        frame_Image = ttkb.Frame(toplevel, padding=10)
        frame_Image.grid(row=0, column=0, sticky="nsew", padx=2, pady=2)

        img_png = ImageTk.PhotoImage(Image.open(resourcePath("assets/Borel-Maisonny.png")))
        image_BM = ttkb.Label(frame_Image, image=img_png)
        image_BM.image = img_png
        image_BM.pack(side="bottom", fill="both", expand=True)

    def toplevel_AC():
        'Affiche l’abécédaire Consigny.'
        toplevel = ttkb.Toplevel(root)
        toplevel.title(f"Abécédaire Consigny - MAEL Gen {qrgen_version}")
        toplevel.attributes('-topmost', 1)
        toplevel.resizable(width=False, height=False)

        toplevel.iconphoto(False, tk.PhotoImage(file=resourcePath('assets/icon.png')))

        frame_Image = ttkb.Frame(toplevel, padding=10)
        frame_Image.grid(row=0, column=0, sticky="nsew", padx=2, pady=2)

        img_png = ImageTk.PhotoImage(Image.open(resourcePath("assets/Abecedaire_Consigny.png")))
        image_BM = ttkb.Label(frame_Image, image=img_png)
        image_BM.image = img_png
        image_BM.pack(side="bottom", fill="both", expand=True)

    # ---------   Menu / sous-menus des langues   ---------#

    # Création du menu "Langues"
    menuLangue = ttkb.Menu(menuBar, tearoff=0)
    menuBar.add_cascade(label="Langues", menu=menuLangue)

    # Création du menu "A" --> Va avoir des sous-menus
    menu_A = ttkb.Menu(menuBar, tearoff=0)
    menuLangue.add_cascade(label="A", menu=menu_A)

    list_A = ["Afrikaans af-ZAF", "Allemand de-DEU", "Anglais en-AUS",
              "Anglais en-IND", "Anglais en-GBR", "Anglais en-USA",
              "Arabe ar-SAU"]

    for name in list_A:
        command = lambda n=name: extract_lang_pays(n)
        menu_A.add_command(label=name, command=command)

    # Création du menu "B-D" --> Va avoir des sous-menus
    menu_B_D = ttkb.Menu(menuBar, tearoff=0)
    menuLangue.add_cascade(label="B-D", menu=menu_B_D)

    list_B_D = ["Basque eu-ESP", "Bengali bn-IND", "Bulgare bg-BGR", "Catalan ca-ESP",
                "Chinois zh-CHN", "Coréen ko-KOR", "Danois da-DNK"]

    for name in list_B_D:
        command = lambda n=name: extract_lang_pays(n)
        menu_B_D.add_command(label=name, command=command)

    # Création du menu "E-G" --> Va avoir des sous-menus
    menu_E_G = ttkb.Menu(menuBar, tearoff=0)
    menuLangue.add_cascade(label="E-G", menu=menu_E_G)

    list_E_G = ["Espagnol es-ESP", "Espagnol es-USA", "Finnois fi-FIN", "Français fr-CAN",
                "Français fr-FRA", "Galicien gl-ESP", "Grec el-GRC", "Gujarati gu-IND"]

    for name in list_E_G:
        command = lambda n=name: extract_lang_pays(n)
        menu_E_G.add_command(label=name, command=command)

    # Création du menu "H-K" --> Va avoir des sous-menus
    menu_H_K = ttkb.Menu(menuBar, tearoff=0)
    menuLangue.add_cascade(label="H-K", menu=menu_H_K)

    list_H_K = ["Hébreu he-ISR", "Hindi hi-IND", "Hongrois hu-HUN", "Indonésien id-IDN",
                "Islandais is-ISL", "Italien it-ITA", "Japonais ja-JPN"]

    for name in list_H_K:
        command = lambda n=name: extract_lang_pays(n)
        menu_H_K.add_command(label=name, command=command)

    # Création du menu "L-M" --> Va avoir des sous-menus
    menu_L_M = ttkb.Menu(menuBar, tearoff=0)
    menuLangue.add_cascade(label="L-M", menu=menu_L_M)

    list_L_M = ["Kannada kn-IND", "Letton lv-LVA", "Lituanien lt-LTU", "Malais ms-MYS",
                "Malayalam ml-IND", "Marathi mr-IND"]

    for name in list_L_M:
        command = lambda n=name: extract_lang_pays(n)
        menu_L_M.add_command(label=name, command=command)

    # Création du menu "N-P" --> Va avoir des sous-menus
    menu_N_P = ttkb.Menu(menuBar, tearoff=0)
    menuLangue.add_cascade(label="N-P", menu=menu_N_P)

    list_N_P = ["Néerlandais nl-BEL", "Néerlandais nl-NLD", "Norvégien nb-NOR", "Panjabi pa-IND",
                "Philippin tl-PHL", "Polonais pl-POL", "Portugais pt-BRA", "Portugais pt-PRT"]

    for name in list_N_P:
        command = lambda n=name: extract_lang_pays(n)
        menu_N_P.add_command(label=name, command=command)

    # Création du menu "Q-S" --> Va avoir des sous-menus
    menu_Q_S = ttkb.Menu(menuBar, tearoff=0)
    menuLangue.add_cascade(label="Q-S", menu=menu_Q_S)

    list_Q_S = ["Roumain ro-ROU", "Russe ru-RUS", "Serbe sr-SRB", "Slovaque sk-SVK", "Suédois sv-SWE"]

    for name in list_Q_S:
        command = lambda n=name: extract_lang_pays(n)
        menu_Q_S.add_command(label=name, command=command)

    # Création du menu "T-Z" --> Va avoir des sous-menus
    menu_T_Z = ttkb.Menu(menuBar, tearoff=0)
    menuLangue.add_cascade(label="T-Z", menu=menu_T_Z)

    list_T_Z = ["Tamoul ta-IND", "Tchèque cs-CZE", "Télougou te-IND", "Thaï th-THA",
                "Turc tr-TUR", "Ukrainien uk-UKR", "Vietnamien vi-VNM"]

    for name in list_T_Z:
        command = lambda n=name: extract_lang_pays(n)
        menu_T_Z.add_command(label=name, command=command)

    # Création du menu "Spécial" --> Va avoir des sous-menus
    menu_Special = ttkb.Menu(menuBar, tearoff=0)
    menuLangue.add_cascade(label="Spécial", menu=menu_Special)
    menu_Special.add_command(label="Sons Borel-Maisonny", command=borel_Maisonny)
    menu_Special.add_command(label="Abécédaire Consigny FR", command=abeced_Consigny_fr)
    menu_Special.add_command(label="Abécédaire Consigny ES", command=abeced_Consigny_es)

    # ---------   Menu "Paramètres"   ---------#

    menuParam = ttkb.Menu(menuBar, tearoff=0)
    menuBar.add_cascade(label="Paramètres", menu=menuParam)

    # ---------   Sous-menu "Robustesse"   ---------#

    menuRobust = ttkb.Menu(menuParam, tearoff=0)
    menuParam.add_cascade(label="Robustesse", menu=menuRobust)

    txt_07 = "  7% : moins robuste - mois grand"
    txt_15 = " 15%"
    txt_25 = " 25%"
    txt_30 = " 30% : plus robuste - plus grand"

    if global_errCorr == 1:
        txt_07 = f"*{txt_07}"
    elif global_errCorr == 0:
        txt_15 = f"*{txt_15}"
    elif global_errCorr == 2:
        txt_30 = f"*{txt_30}"
    else:
        txt_25 = f"*{txt_25}"

    menuRobust.add_command(label=txt_07, command=Robust_Bas)
    menuRobust.add_command(label=txt_15, command=Robust_Moy)
    menuRobust.add_command(label=txt_25, command=Robust_Qua)
    menuRobust.add_command(label=txt_30, command=Robust_Haut)

    # ---------   Sous-menu "Vertical / Horizontal"   ---------#

    dp = disp

    if disp == "h":
        text_menu = "Disposition vertical"
    else:
        text_menu = "Disposition horizontal"

    def relaunch_new_disp_param(d=dp, txt=text_menu):
        'Recrée la fenêtre selon le paramètre d’affichage choisi.'
        nonlocal id_boucle
        nonlocal id_debounce
        global global_text_saisi
        global global_size

        menuParam.entryconfigure(1, label=txt)

        # --- Sauvegarde de l'état AVANT destruction de la fenêtre ---
        global_text_saisi = text_saisi.get("1.0", tk.END).strip()
        global_size = entry_size.get()

        if d == "h":
            d = "v"
        else:
            d = "h"

        # Annuler d'abord la boucle périodique, puis remettre id_boucle à None
        if id_boucle is not None:
            root.after_cancel(id_boucle)
            id_boucle = None
        # Annuler aussi le debounce éventuellement en cours
        if id_debounce is not None:
            root.after_cancel(id_debounce)
            id_debounce = None

        root.destroy()

        # =================================================================
        #   CORRECTION : réinitialiser le singleton Style de ttkbootstrap
        # =================================================================
        # Style est un singleton qui conserve une référence vers la fenêtre
        # sur laquelle il a été créé. Après root.destroy(), cette référence
        # devient orpheline, et la nouvelle ttkb.Window() ne peut plus
        # appliquer le thème (les widgets retombent sur le gris par défaut
        # de ttk).
        #
        # En remettant Style.instance à None, on force ttkbootstrap à
        # recréer un Style propre, rattaché à la nouvelle fenêtre.
        ttkb.Style.instance = None

        application(d)

    menuParam.add_command(label=text_menu, command=relaunch_new_disp_param)

    # ---------   Sous-menu "Thème"   ---------#

    # Bascule entre thème clair ("litera") et thème sombre ("darkly").
    # Le libellé de l'entrée indique l'action à venir :
    #   - en thème clair   → "Thème sombre"
    #   - en thème sombre  → "Thème clair"
    #
    # Le changement de thème est appliqué à chaud via Style.theme_use().
    # Les styles personnalisés des boutons de mode, les couleurs du widget
    # de saisie et les icônes sensibles au thème sont réinstallés/mis à jour.

    def toggle_theme():
        'Bascule le thème et actualise les couleurs.'
        global global_theme
        nonlocal TEXT_SAISI_BG, TEXT_SAISI_FG, photo_copy

        # Inverser le thème courant
        if global_theme == "litera":
            global_theme = "darkly"
        else:
            global_theme = "litera"

        # Appliquer le nouveau thème à la fenêtre
        root.style.theme_use(global_theme)

        # Réinstaller les styles personnalisés des boutons de mode :
        # leur fond doit suivre le nouveau thème (clair ou sombre).
        _install_custom_button_styles(root.style)

        # Recalculer et appliquer les couleurs du widget de saisie selon
        # le nouveau thème.
        TEXT_SAISI_BG, TEXT_SAISI_FG = _get_text_saisi_colors(root.style)
        text_saisi.configure(bg=TEXT_SAISI_BG, fg=TEXT_SAISI_FG)

        # Restaurer la bordure colorée du cadre QR (tk.Frame, fond posé
        # manuellement : theme_use() peut le réinitialiser).
        frame_qr.config(background=color_mode[global_mode])

        # Mettre à jour le libellé de l'entrée de menu
        # (index 2 : Robustesse = 0, Disposition = 1, Thème = 2)
        if global_theme == "litera":
            menuParam.entryconfigure(2, label="Thème sombre")
        else:
            menuParam.entryconfigure(2, label="Thème clair")

        # =================================================================
        #   Rechargement des icônes sensibles au thème
        # =================================================================
        # Icône du bouton "Copier" (utilisée une seule fois, à la création) :
        # il faut donc explicitement la remplacer.
        photo_copy = tk.PhotoImage(file=icon_path("Copy-20px-QR.png"))
        button_copy.config(image=photo_copy)

        # Icône mémoire : son contenu dépend de l'état du presse-papier.
        # On relance un scan complet pour recharger la bonne icône (png, str
        # ou vid) dans la variante correspondant au nouveau thème.
        scan_clipboard()

    # Libellé initial selon le thème de démarrage
    theme_label = "Thème sombre" if global_theme == "litera" else "Thème clair"
    menuParam.add_command(label=theme_label, command=toggle_theme)

    # ---------   Menu "Outils"   ---------#

    menuOutils = ttkb.Menu(menuBar, tearoff=0)
    menuBar.add_cascade(label="Outils", menu=menuOutils)

    menuOutils.add_command(label="Verif-PDF", command=verif_pdf)
    menuOutils.add_command(label="PDF2App", command=pdf2app)

    def toplevel_mael_scan():
        """Affiche le bouton image qui ouvre MAEL Scan dans le navigateur."""
        toplevel = ttkb.Toplevel(root)
        toplevel.title("MAEL Scan")
        toplevel.resizable(width=False, height=False)
        toplevel.transient(root)

        # Garder ce petit panneau au-dessus des autres fenêtres et le faire
        # apparaître devant au moment de sa création. Le focus est forcé une
        # seule fois (après le mapping) : aucun rappel périodique ne le reprend.
        toplevel.attributes("-topmost", True)

        def raise_mael_scan_once():
            'Rend visible et active la fenêtre MAEL Scan existante.'
            if toplevel.winfo_exists():
                toplevel.deiconify()
                toplevel.attributes("-topmost", True)
                toplevel.lift()
                toplevel.focus_force()

        toplevel.after_idle(raise_mael_scan_once)

        # Style dédié : léger relief au repos, enfoncement pendant l'état
        # ttk "pressed" (retour automatique au relâchement du clic).
        scan_button_style = "MaelScan.TButton"
        root.style.configure(scan_button_style, relief="raised", borderwidth=2)
        root.style.map(
            scan_button_style,
            relief=[("pressed", "sunken"), ("!pressed", "raised")],
        )

        image_path = resourcePath("mael_scan_assets/MAEL_SCAN_JS_250px.png")
        try:
            img_scan = ImageTk.PhotoImage(
                Image.open(image_path).convert("RGBA").resize((250, 250))
            )
            button_scan = ttkb.Button(
                toplevel,
                image=img_scan,
                padding=0,
                style=scan_button_style,
                command=lambda: webbrowser.open("https://yobeco.github.io/MAEL_Scan_JS"),
            )
            # Tk ne conserve pas la référence Python à l'image : garder l'objet vivant.
            button_scan.image = img_scan
        except (OSError, ValueError) as exc:
            # Ne pas empêcher l'ouverture du lien si l'asset n'est pas livré.
            button_scan = ttkb.Button(
                toplevel,
                text="Image MAEL Scan indisponible",
                style=scan_button_style,
                command=lambda: webbrowser.open("https://yobeco.github.io/MAEL_Scan_JS"),
            )
            button_scan.configure(width=32)

        button_scan.pack(padx=8, pady=8, ipadx=0, ipady=0)
        if not os.path.isfile(image_path):
            button_scan.configure(text="Image MAEL Scan indisponible")
            button_scan.image_path = image_path

    menuOutils.add_command(label="MAEL Scan", command=toplevel_mael_scan)

    # ---------   Menu "Information"   ---------#

    menuInfos = ttkb.Menu(menuBar, tearoff=0)
    menuBar.add_cascade(label="Infos", menu=menuInfos)
    menuInfos.add_command(label='Aide', command=toplevel_aide)
    menuInfos.add_command(label='Sons Borel-Maisonny', command=toplevel_BM)
    menuInfos.add_command(label='Abécédaire Consigny', command=toplevel_AC)
    menuInfos.add_command(label='À propos de "MAEL Gen"', command=toplevel_info)

    root.config(menu=menuBar)

    # ---------   Labels de langue et de pays   --------- #
    # Note : plus de label vide ici. Sous ttkbootstrap, les marges internes
    # des widgets ttk placent naturellement label_lang au bon niveau, sans
    # avoir besoin du petit label-espaceur qui existait en Tkinter pur.

    label_lang = ttkb.Label(
        frame_lang,
        textvariable=langue,
        font=("Arial", 10, "italic"),
    )
    label_lang.pack(ipadx=0, ipady=0, pady=0, side=tk.TOP)

    label_pay = ttkb.Label(
        frame_lang,
        textvariable=pays,
        font=("Arial", 8, "italic"),
    )
    label_pay.pack(ipadx=0, ipady=0, pady=0, side=tk.TOP)

    # ---------   Création d'un Label() pour afficher mode dictée / lecture / épeler   --------- #

    label_mode = ttkb.Label(
        frame_lang,
        text="",
        font=("Arial", 10, "italic"),
    )
    label_mode.pack(ipadx=0, ipady=2, pady=2, side=tk.TOP)

    # ---------   Initialisation du label_mode selon le mode de démarrage    ---------#

    if global_mode == "lire":
        label_mode.config(text="Lect", foreground=color_mode["lire"])
    if global_mode == "dicter":
        label_mode.config(text="Dict", foreground=color_mode["dicter"])
    if global_mode == "epeler":
        label_mode.config(text="Épel", foreground=color_mode["epeler"])
    if global_mode == "cacher":
        label_mode.config(text="Cach", foreground=color_mode["cacher"])

    # ---------   Bouton pour copier le code QR    ---------#

    def copy_QR():
        'Copie le QR courant s’il a été généré.'
        if not qr_deja_genere:
            return
        copie_png(tempPath("QR_Tempor.png"))

    # Icône du bouton selon le thème courant (variante "-W" en mode sombre).
    photo_copy = tk.PhotoImage(file=icon_path("Copy-20px-QR.png"))

    button_copy = ttkb.Button(
        frame_lang,
        image=photo_copy,
        command=copy_QR,
        state="disabled",
        bootstyle="secondary-outline",
    )
    button_copy.pack(ipadx=0, ipady=0, pady=1, side=tk.TOP)

    # ---------   Widget Text() pour recevoir le texte à mettre dans le code QR    ---------#

    text_saisi = ttkb.Text(frame_data, width=30, height=5)
    text_saisi.pack(side=tk.LEFT)

    # Appliquer les couleurs adaptées au thème dès la création
    text_saisi.configure(bg=TEXT_SAISI_BG, fg=TEXT_SAISI_FG)

    def delete_png(event):
        'Retire du champ texte le contenu identifié comme PNG.'
        string = "0x89 0x50"
        index = text_saisi.search(string, "1.0", "end")
        if index:
            text_saisi.delete(index, "end")

    def paste_text(event):
        'Remplace le texte par le presse-papiers puis actualise le QR.'
        text_saisi.delete("1.0", tk.END)
        text_saisi.event_generate('<<Paste>>')

        global global_errCorr
        qr_actu(event, global_errCorr, 1)

    text_saisi.bind("<Control-v>", delete_png)

    def on_key_release(event):
        'Programme l’actualisation du QR après la frappe.'
        nonlocal id_debounce
        if id_debounce is not None:
            root.after_cancel(id_debounce)
        id_debounce = root.after(300, lambda: qr_actu(None, global_errCorr, 1))

    text_saisi.bind("<KeyRelease>", on_key_release)
    text_saisi.bind("<Button-3>", paste_text)

    # ============================================================ #
    #   Zone "Paramètres" : [icone] [Taille] [Mode] [mémoire]      #
    # ============================================================ #

    # ---------   Logo de l'application, tout à gauche   ---------#

    icon_logo = ImageTk.PhotoImage(Image.open(resourcePath("assets/icon-20px.png")))
    label_logo = ttkb.Label(frame_settings, image=icon_logo)
    label_logo.grid(row=0, column=0, padx=(ecart, 20), sticky="w")

    # ---------   Sous-frame "Taille" (label au-dessus, entrée en dessous)   ---------#

    frame_size = ttkb.Frame(frame_settings)
    frame_size.grid(row=0, column=1, padx=ecart, sticky="nsew")

    label_size = ttkb.Label(
        frame_size,
        text="Taille :",
        font=("Arial", 11),
    )
    label_size.grid(row=0, column=0)

    entry_size = ttkb.Entry(frame_size, width=5, justify="center")
    entry_size.insert(0, global_size)
    entry_size.grid(row=1, column=0, pady=2)

    entry_size.bind("<Return>", lambda event: qr_actu(event, global_errCorr, 1))
    entry_size.bind("<KP_Enter>", lambda event: qr_actu(event, global_errCorr, 1))
    entry_size.bind("<Control-v>",
                    lambda event: root.after_idle(
                        lambda: qr_actu(None, global_errCorr, 1)
                    ))

    # ---------   Sous-frame "Mode" (label au-dessus, boutons en dessous)   ---------#

    frame_mode = ttkb.Frame(frame_settings)
    frame_mode.grid(row=0, column=2, padx=ecart, sticky="nsew")

    label_mode_titre = ttkb.Label(
        frame_mode,
        text="Mode :",
        font=("Arial", 11),
    )
    label_mode_titre.grid(row=0, column=0, columnspan=4, pady=(0, 2))

    # ---------   Boutons de mode : L / E / C / D   ---------#
    # Chaque bouton utilise un style personnalisé défini au démarrage
    # par _install_custom_button_styles() :
    #   L (bleu)   : style "Lecture.TButton"
    #   E (vert)   : style "Epeler.TButton"
    #   C (violet) : style "Reserve.TButton" (désactivé)
    #   D (rouge)  : style "Dicter.TButton"
    #
    # L'effet de survol est géré par style.map() côté ttkbootstrap,
    # ce qui remplace l'ancien bind_hover() manuel.

    def mode_lire():
        'Active le mode de lecture et régénère le QR.'
        global global_mode
        global_mode = "lire"
        label_mode.config(text="Lect", foreground=color_mode["lire"])
        qr_actu(None, global_errCorr, 1)

    def mode_epeler():
        'Active le mode d’épellation et régénère le QR.'
        global global_mode
        global_mode = "epeler"
        label_mode.config(text="Épel", foreground=color_mode["epeler"])
        qr_actu(None, global_errCorr, 1)

    def mode_dicter():
        'Active le mode de dictée et régénère le QR.'
        global global_mode
        global_mode = "dicter"
        label_mode.config(text="Dict", foreground=color_mode["dicter"])
        qr_actu(None, global_errCorr, 1)

    def mode_cacher():
        'Active le mode de dissimulation et régénère le QR.'
        global global_mode
        global_mode = "cacher"
        label_mode.config(text="Cach", foreground=color_mode["cacher"])
        qr_actu(None, global_errCorr, 1)

    btn_common = {
        "width": 2,
        "padding": (1, 0),
    }

    button_L = ttkb.Button(
        frame_mode, text="L",
        style="Lecture.TButton",
        command=mode_lire,
        **btn_common,
    )
    button_L.grid(row=1, column=0, padx=1)

    button_E = ttkb.Button(
        frame_mode, text="E",
        style="Epeler.TButton",
        command=mode_epeler,
        **btn_common,
    )
    button_E.grid(row=1, column=1, padx=1)

    button_C = ttkb.Button(
        frame_mode, text="C",
        style="Reserve.TButton",
        command=mode_cacher,
        **btn_common,
    )
    button_C.grid(row=1, column=2, padx=1)

    button_D = ttkb.Button(
        frame_mode, text="D",
        style="Dicter.TButton",
        command=mode_dicter,
        **btn_common,
    )
    button_D.grid(row=1, column=3, padx=1)

    # ---------   Mémoire de travail, tout à droite   ---------#

    # Icône initiale selon le thème courant (variante "-W" en mode sombre).
    icon_mem_str = ImageTk.PhotoImage(Image.open(icon_path("PP-vid-20px.png")))
    label_mem = ttkb.Label(frame_settings, image=icon_mem_str)
    label_mem.grid(row=0, column=3, padx=7, sticky="e")

    # ---------   Répartition équilibrée des colonnes de frame_settings   ---------#

    frame_settings.columnconfigure(0, weight=0)
    frame_settings.columnconfigure(1, weight=1)
    frame_settings.columnconfigure(2, weight=1)
    frame_settings.columnconfigure(3, weight=0)
    frame_settings.rowconfigure(0, weight=1)

    def actu_icon_mem(mem):
        # Icône sélectionnée selon le thème courant (variante "-W" en mode sombre).
        'Actualise l’icône selon le type de presse-papiers.'
        icon_mem_png = ImageTk.PhotoImage(Image.open(icon_path(f"PP-{mem}-20px.png")))
        label_mem.configure(image=icon_mem_png)
        label_mem.image = icon_mem_png

    def scan_clipboard():
        # Sous Wayland, la sélection Tk peut ne plus être accessible lorsque
        # MAEL n'a pas le focus. wl-paste interroge le presse-papier du
        # compositeur et fournit les types proposés sans dépendre du focus.
        # Cette voie est volontairement limitée à Linux/Wayland ; les autres
        # plateformes conservent exactement leur détection Tk habituelle.
        'Détecte si le presse-papiers contient une image ou du texte.'
        if platform.system() == "Linux" and _session_clip == "wayland":
            try:
                resultat_types = subprocess.run(
                    ["wl-paste", "--list-types"],
                    capture_output=True, check=True, timeout=1,
                )
                types = resultat_types.stdout.decode("utf-8", errors="replace").lower().splitlines()
                if any(type_clip.strip() == "image/png" for type_clip in types):
                    actu_icon_mem("png")
                else:
                    type_texte = next(
                        (type_clip.strip() for type_clip in types
                         if type_clip.strip().startswith("text/")
                         or type_clip.strip() in ("utf8_string", "string", "text")),
                        None,
                    )
                    if type_texte is None:
                        actu_icon_mem("vid")
                    else:
                        resultat_contenu = subprocess.run(
                            ["wl-paste", "--no-newline", "--type", type_texte],
                            capture_output=True, check=True, timeout=1,
                        )
                        contenu = resultat_contenu.stdout.decode("utf-8", errors="replace")
                        actu_icon_mem("png" if "0x89 0x50" in contenu else "str")
            except (subprocess.CalledProcessError, subprocess.TimeoutExpired,
                    FileNotFoundError, OSError):
                actu_icon_mem("vid")
            return

        try:
            contenu = root.clipboard_get()

            if "0x89 0x50" in contenu:
                actu_icon_mem("png")
            else:
                actu_icon_mem("str")

        except tk.TclError:
            actu_icon_mem("vid")

            if platform.system() in ('Windows', 'Darwin'):
                actu_icon_mem("png")
            elif platform.system() == 'Linux':
                try:
                    targets = root.clipboard_get(type="TARGETS")
                    if "image/png" in str(targets).lower():
                        actu_icon_mem("png")
                except tk.TclError:
                    pass

    def periodic_scan_clipboard():
        'Planifie la prochaine vérification du presse-papiers.'
        nonlocal id_boucle
        scan_clipboard()
        id_boucle = root.after(500, periodic_scan_clipboard)

    periodic_scan_clipboard()

    # ---------   Label() recevant les images de codes QR   ---------#

    img_code = ImageTk.PhotoImage(Image.open(resourcePath("assets/Bienvenue.png")))
    label_qr = ttkb.Label(frame_qr, image=img_code)
    label_qr.pack()

    # ---------   Restauration de l'état si changement de disposition ---------#
    if global_text_saisi:
        text_saisi.insert("1.0", global_text_saisi)
        qr_actu(None, global_errCorr, 1)

    # ---------   Fermer l'application avec "ctrl+q"   ---------#

    def quit_application(event):
        'Annule les rappels et ferme l’application.'
        nonlocal id_boucle
        nonlocal id_debounce
        if id_boucle is not None:
            root.after_cancel(id_boucle)
            id_boucle = None
        if id_debounce is not None:
            root.after_cancel(id_debounce)
            id_debounce = None
        root.destroy()

    root.bind_all("<Control-q>", quit_application)

    # En cas d'outil Linux absent, rendre toute action de l'interface
    # indisponible. Les champs de saisie restent éditables (sans raccourcis
    # applicatifs); fermeture par la croix de la fenêtre reste opérationnelle.
    if linux_copie_indisponible:
        def neutraliser_actions():
            'Désactive les actions si la copie Linux échoue.'
            try:
                if not root.winfo_exists():
                    return
            except tk.TclError:
                # La fenêtre a pu être détruite entre deux callbacks Tk.
                return
            def parcourir(parent):
                'Parcourt et neutralise les commandes interactives.'
                for widget in parent.winfo_children():
                    # Les fenêtres séparées (notamment la boîte de dialogue
                    # d'installation) ne font pas partie des commandes MAEL.
                    if isinstance(widget, tk.Toplevel):
                        continue
                    classe = widget.winfo_class().lower()
                    est_bouton = any(nom in classe for nom in
                                     ("button", "menubutton", "checkbutton", "radiobutton"))
                    try:
                        a_bind_clic = bool(widget.bind("<Button-1>"))
                    except tk.TclError:
                        a_bind_clic = False
                    if est_bouton or a_bind_clic:
                        # Intercepter config/configure afin que les callbacks
                        # ne puissent jamais réactiver un bouton verrouillé.
                        if est_bouton and not getattr(widget, "_mael_locked", False):
                            original_configure = widget.configure
                            def configure_verrouille(cnf=None, _original=original_configure, **kwargs):
                                'Force le widget à rester désactivé.'
                                if isinstance(cnf, dict):
                                    cnf = dict(cnf)
                                    if "state" in cnf:
                                        cnf["state"] = "disabled"
                                if "state" in kwargs:
                                    kwargs["state"] = "disabled"
                                return _original(cnf, **kwargs)
                            widget.configure = configure_verrouille
                            widget.config = configure_verrouille
                            if hasattr(widget, "state"):
                                original_state = widget.state
                                def state_verrouille(statespec=None, _original=original_state):
                                    'Empêche la réactivation du widget.'
                                    if statespec is None:
                                        return _original()
                                    states = [statespec] if isinstance(statespec, str) else list(statespec)
                                    states = [state for state in states if state != "!disabled"]
                                    if "disabled" not in states:
                                        states.append("disabled")
                                    return _original(states)
                                widget.state = state_verrouille
                            widget._mael_locked = True
                        if a_bind_clic and not est_bouton:
                            try:
                                widget.unbind("<Button-1>")
                            except tk.TclError:
                                pass
                            if not getattr(widget, "_mael_click_locked", False):
                                original_bind = widget.bind
                                def bind_verrouille(sequence=None, func=None, add=None,
                                                    _original=original_bind):
                                    'Empêche le rétablissement des clics.'
                                    if sequence == "<Button-1>" and func is not None:
                                        return None
                                    return _original(sequence, func, add)
                                widget.bind = bind_verrouille
                                widget._mael_click_locked = True
                        try:
                            widget.configure(state="disabled")
                        except (tk.TclError, TypeError):
                            pass
                    if isinstance(widget, tk.Menu):
                        if not getattr(widget, "_mael_menu_locked", False):
                            original_entryconfigure = widget.entryconfigure
                            def entryconfigure_verrouille(index, cnf=None,
                                                          _original=original_entryconfigure, **kwargs):
                                'Maintient les entrées du menu désactivées.'
                                if isinstance(cnf, dict):
                                    cnf = dict(cnf)
                                    cnf["state"] = "disabled"
                                kwargs["state"] = "disabled"
                                return _original(index, cnf, **kwargs)
                            widget.entryconfigure = entryconfigure_verrouille
                            widget.entryconfig = entryconfigure_verrouille
                            widget._mael_menu_locked = True
                        try:
                            dernier = widget.index("end")
                            if dernier is not None:
                                for index in range(dernier + 1):
                                    widget.entryconfigure(index, state="disabled")
                        except tk.TclError:
                            pass
                    parcourir(widget)
            parcourir(root)

            # Les menus Tk ne sont pas toujours renvoyés par winfo_children();
            # partir explicitement de la barre attachée à la fenêtre.
            def neutraliser_menu(menu):
                'Désactive les entrées du menu et sous-menus.'
                if getattr(menu, "_mael_menu_locked", False):
                    # Les états peuvent avoir été retouchés par un callback.
                    pass
                else:
                    original_entryconfigure = menu.entryconfigure
                    def entryconfigure_verrouille(index, cnf=None,
                                                  _original=original_entryconfigure, **kwargs):
                        'Maintient les entrées du menu désactivées.'
                        if isinstance(cnf, dict):
                            cnf = dict(cnf)
                            cnf["state"] = "disabled"
                        kwargs["state"] = "disabled"
                        return _original(index, cnf, **kwargs)
                    menu.entryconfigure = entryconfigure_verrouille
                    menu.entryconfig = entryconfigure_verrouille
                    menu._mael_menu_locked = True
                dernier = menu.index("end")
                if dernier is None:
                    return
                for index in range(dernier + 1):
                    try:
                        if menu.type(index) == "cascade":
                            sous_menu = menu.nametowidget(menu.entrycget(index, "menu"))
                            neutraliser_menu(sous_menu)
                        menu.entryconfigure(index, state="disabled")
                    except tk.TclError:
                        pass
            try:
                nom_menu = root.cget("menu")
                if nom_menu:
                    neutraliser_menu(root.nametowidget(nom_menu))
            except tk.TclError:
                pass

            # La seule touche de commande globale est Ctrl+Q; désactiver sa
            # commande sans toucher à la fermeture native de la fenêtre.
            root.bind_all("<Control-q>", lambda event: "break")
            root.after(250, neutraliser_actions)

        neutraliser_actions()

        if not _clip_alert_shown:
            _clip_alert_shown = True
            if _session_clip == "wayland":
                message_install = "Wayland détecté, mais wl-copy est absent.\n\nInstallez-le avec :\n    sudo apt install wl-clipboard\n\nPuis relancez MAEL Gen."
            elif _session_clip == "x11":
                message_install = "X11 détecté, mais xclip est absent.\n\nInstallez-le avec :\n    sudo apt install xclip\n\nPuis relancez MAEL Gen."
            else:
                message_install = ("Session graphique Linux inconnue : aucun outil de presse-papier adapté n'a été détecté.\n\n"
                                  "Wayland : sudo apt install wl-clipboard\n"
                                  "X11 : sudo apt install xclip\n\nPuis relancez MAEL Gen.")
            root.after(200, lambda: Messagebox.show_error(
                message_install, "Outil presse-papier Linux manquant", parent=root
            ))

    ###### BOUCLE PRINCIPALE DE TKinter ######

    root.mainloop()

def main() -> None:
    """Point d'entrée : lance MAEL Gen en mode horizontal."""
    disp = "h"               # Commencer en mode horizontal
    application(disp)        # Lancer la fonction principale


if __name__ == "__main__":
    main()
