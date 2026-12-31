"""
qr_dto.py — Data Transfer Objects (DTO) immuables partagés par l'écosystème QR.

Ce module est neutre dans le graphe de dépendances :
  - il n'importe rien d'autre que la bibliothèque standard (dataclasses, typing) ;
  - il n'effectue aucune I/O ;
  - il ne contient aucune logique métier autre que des propriétés calculées pures ;
  - il ne connaît ni le hardware d'acquisition (zxingcpp, OpenCV, caméra…),
    ni l'obfuscation (MAEL_obfus), ni la présentation (couleurs, PDF).

Rôle central : définir les objets de transfert neutres échangés entre modules,
notamment le canal ScanStatus utilisé par la GUI MAEL Scan pour tout message
destiné à son widget texte.

    qr_scan  ──produit──►  RawQr  ──consommé par──►  qr_parse
    qr_parse ──produit──►  TtsItem, CloudItem ou WifiItem ──consommés par──►  les UI
    services/UI ──soumettent──► ScanStatus ──consommé sur le thread UI──► Texte MAEL Scan

Convention de nommage :
  - Les champs sont en anglais (`text`, `format`…) pour rester cohérents avec
    la nomenclature Python et l'API zxingcpp.
  - Les champs métier restent neutres (`lang`, `mode`), leur vocabulaire est
    francophone (`"lire"`, `"dicter"`, `"epeler"`).

⚠️  Attention au doublon sémantique du nom `text` :
  - RawQr.text  = texte **brut tel que lu par le scanner** (encore obfusqué).
  - TtsItem.text = texte **clair, déobfusqué et nettoyé** (préfixe et suffixe retirés).
  Ce sont deux contenus distincts, à deux stades différents du pipeline.
"""

from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any, Optional


# ======================================================================
# Les constantes de mode vivent dans qr_parse afin que ce module reste
# limité aux DTO et n’introduise aucune dépendance circulaire.
# ======================================================================

# ======================================================================
#          DTO RawQr — sortie de qr_scan, entrée de qr_parse
# ======================================================================
@dataclass(frozen=True, slots=True)
class RawQr:
    'Décrit les données QR observées ou préparées pour la synthèse vocale.'

    text: str
    position: Any
    format: str
    ec_level: Optional[str]

    # ------------------------------------------------------------------
    # Propriétés géométriques dérivées
    # ------------------------------------------------------------------
    # Ces propriétés décrivent intrinsèquement le QR physique : elles
    # ne relèvent pas d'une décision d'analyse, mais d'une lecture de
    # sa géométrie. Elles sont donc légitimement placées ici, sur le
    # DTO, plutôt que dans qr_parse.

    @property
    def center_y(self) -> float:
        """Ordonnée du centre vertical du QR (moyenne haut/bas gauche)."""
        return (self.position.top_left.y + self.position.bottom_left.y) / 2.0

    @property
    def height(self) -> float:
        """Hauteur du QR (valeur absolue de la différence haut/bas à gauche)."""
        return abs(self.position.bottom_left.y - self.position.top_left.y)

    @property
    def left_x(self) -> float:
        """Abscisse du bord gauche du QR (coin supérieur gauche)."""
        return self.position.top_left.x


# ======================================================================
# DTO ScanStatus : message unique destiné au texte de MAEL Scan.
# ======================================================================
@dataclass(frozen=True, slots=True)
class ScanStatus:
    'Message destiné au texte de statut de MAEL Scan.'

    message: str
    generation: int | None = None


# ======================================================================
# DTO TtsItem — sortie de qr_parse pour les contenus à lire
# ======================================================================
@dataclass(frozen=True, slots=True)
class TtsItem:
    """Contenu textuel enrichi à restituer par synthèse vocale.
            raw         --> Structure de données contenue dans le code QR
            original    --> texte obfusqué
            text        --> texte désobfusqué
            lang        --> Langue pour configuer TTS
            mode        --> Mode pour adapter le contenu vers TTS

    """

    raw: RawQr
    original: str
    text: str
    lang: Optional[str]
    mode: str


# ======================================================================
# DTO CloudItem : résultat de qr_parse pour les services cloud.
# ======================================================================
@dataclass(frozen=True, slots=True)
class CloudItem:
    """Identifiant d’un document ou service cloud."""

    raw: RawQr
    mode: str
    id: str


# ======================================================================
# DTO WifiItem — sortie de qr_parse pour les paramètres Wi-Fi
# ======================================================================
@dataclass(frozen=True, slots=True)
class WifiItem:
    """Paramètres d’un réseau Wi-Fi encodé dans un QR."""

    raw: RawQr
    mode: str
    type: str
    ssid: str
    password: str = field(repr=False)
    hide: bool = False
    text: str = "Wifi"


# ======================================================================
# DTO TtsSetup — sortie de TtsSetupBuilder pour le module de synthèse
# ======================================================================
@dataclass(frozen=True, slots=True)
class TtsSetup:
    'Décrit les données QR observées ou préparées pour la synthèse vocale.'

    item: TtsItem
    mode: str
    lang: Optional[str]
    to_pronounce: tuple[str, ...] = ()
    to_show: str = ""
    list_gds: tuple[str, ...] = ()

    @property
    def ok(self) -> bool:
        'Indique si la langue a été résolue.'
        return self.lang is not None

    def to_dict(self) -> dict:
        """
        Sérialise la configuration pour la couche TTS.

        La forme retournée est :

        ``{"settings": {"lang": <str|None>},
           "to_pronounce": [<str>, ...],
           "to_show": <str>}``

        ``to_pronounce`` est converti du tuple interne en liste pour
        rester compatible avec les sérialiseurs JSON.
        """
        return {
            "settings": {
                "lang": self.lang,
            },
            "to_pronounce": list(self.to_pronounce),
            "to_show": self.to_show,
        }
