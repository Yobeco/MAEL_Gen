"""Reconstruit les URL de téléchargement des fichiers audio cloud."""
from __future__ import annotations

from typing import Any

from drive_urls import CLOUD_MODES, DOWNLOAD_URL_TEMPLATES, build_download_url

# Vue de compatibilité pour accéder aux métadonnées du fournisseur.
FOURNISSEURS: dict[str, dict[str, str] | None] = {
    mode: ({"nom": CLOUD_MODES[mode], "url": DOWNLOAD_URL_TEMPLATES[mode]}
           if DOWNLOAD_URL_TEMPLATES[mode] is not None else None)
    for mode in CLOUD_MODES
}


def build_url(cloud_item: Any) -> str:
    'Construit l’URL de téléchargement à partir du mode et de l’identifiant.'
    mode = getattr(cloud_item, "mode", None)
    opaque_id = getattr(cloud_item, "id", None)
    if not isinstance(mode, str) or not isinstance(opaque_id, str) or not opaque_id:
        raise ValueError("CloudItem invalide : mode et id non vides sont requis.")
    return build_download_url(mode, opaque_id)


construire_url = build_url
