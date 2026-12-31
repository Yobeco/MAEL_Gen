"""Référence unique des modes cloud MAEL et de leurs URL.

Les QR internes utilisent ``/<mode>/<identifiant-opaque>``. Les URL source
y sont reconnues puis normalisées ; les URL de téléchargement y sont aussi
centralisées pour les objets ``CloudItem``.
"""
from __future__ import annotations

import re
from typing import Final
from urllib.parse import quote, urlencode

# Clés et libellés stables des modes cloud.
CLOUD_MODES: Final[dict[str, str]] = {
    "gd": "Google Drive",
    "nc": "NextCloud",
    "ls": "La Suite Fichiers",
}

# Préfixe QR associé à chaque mode cloud.
INTERNAL_PREFIXES: Final[dict[str, str]] = {
    mode: f"/{mode}/" for mode in CLOUD_MODES
}

# Format de lien source pris en charge pour Google Drive.
# Les paramètres et fragments sont écartés lors de la conversion ;
# seul l’identifiant opaque du fichier reste dans le QR.
SOURCE_URL_RULES: Final[tuple[tuple[str, re.Pattern[str]], ...]] = (
    (
        "gd",
        re.compile(
            r"https?://drive\.google\.com/file/d/([A-Za-z0-9_-]+)(?:/view)?(?:[?#][^\s]*)?",
            re.IGNORECASE,
        ),
    ),
    # Une URL La Suite peut suivre l’UUID d’un chemin. Seul l’UUID est gardé :
    # le suffixe correspond à la navigation, pas à l’identifiant.
    # Les ancres imposent l’hôte HTTPS et le préfixe exacts ;
    # elles refusent aussi les paramètres, fragments et textes adjacents.
    (
        "ls",
        re.compile(
            r"\Ahttps://fichiers\.numerique\.gouv\.fr/explorer/items/files/"
            r"([0-9A-Fa-f]{8}-[0-9A-Fa-f]{4}-[0-9A-Fa-f]{4}-"
            r"[0-9A-Fa-f]{4}-[0-9A-Fa-f]{12})(?:/[^?#\s]*)?\Z"
        ),
    ),
)


# Modèles d’URL de téléchargement à partir d’identifiants opaques.
# ``None`` indique l’absence d’URL de téléchargement générique.
DOWNLOAD_URL_TEMPLATES: Final[dict[str, str | None]] = {
    "gd": "https://drive.google.com/uc?export=download&id={id}",
    "nc": None,  # URL propre à l’instance ou au partage ; pas de point d’accès générique.
    "ls": "https://fichiers.numerique.gouv.fr/api/v1.0/items/{id}/download/",
}




def find_source_url(text: str) -> re.Match[str] | None:
    'Repère une URL source prise en charge dans le texte.'
    for _mode, rule in SOURCE_URL_RULES:
        match = rule.search(text)
        if match:
            return match
    return None


def has_source_url(text: str) -> bool:
    'Indique si le texte contient une URL prise en charge.'
    return find_source_url(text) is not None


def normalize_source_urls(text: str) -> str:
    'Remplace les URL source reconnues par le préfixe cloud MAEL.'
    for mode, rule in SOURCE_URL_RULES:
        text = rule.sub(lambda match: INTERNAL_PREFIXES[mode] + match.group(1), text)
    return text


def build_download_url(mode: str, opaque_id: str) -> str:
    'Reconstruit l’URL de téléchargement à partir du mode et de l’identifiant cloud.'
    template = DOWNLOAD_URL_TEMPLATES.get(mode)
    if mode not in CLOUD_MODES:
        raise ValueError(f"Fournisseur cloud inconnu : {mode!r}")
    if not isinstance(opaque_id, str) or not opaque_id:
        raise ValueError("L'identifiant cloud non vide est requis.")
    if template is None:
        raise NotImplementedError(f"Le fournisseur {mode!r} est réservé mais non configuré.")
    if mode == "ls":
        return template.format(id=quote(opaque_id, safe=""))
    # Encode l’identifiant dans la requête sans perdre ses paramètres.
    base, query = template.split("?", 1)
    values = dict(part.split("=", 1) for part in query.split("&") if "=" in part)
    values["id"] = opaque_id
    return f"{base}?{urlencode(values)}"
