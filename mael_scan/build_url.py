"""Reconstruct download URLs for audio files hosted in supported clouds."""
from __future__ import annotations

from typing import Any

from drive_urls import CLOUD_MODES, DOWNLOAD_URL_TEMPLATES, build_download_url

# Compatibility view for callers that need provider metadata.
FOURNISSEURS: dict[str, dict[str, str] | None] = {
    mode: ({"nom": CLOUD_MODES[mode], "url": DOWNLOAD_URL_TEMPLATES[mode]}
           if DOWNLOAD_URL_TEMPLATES[mode] is not None else None)
    for mode in CLOUD_MODES
}


def build_url(cloud_item: Any) -> str:
    """Build a download URL from an object exposing ``mode`` and ``id``."""
    mode = getattr(cloud_item, "mode", None)
    opaque_id = getattr(cloud_item, "id", None)
    if not isinstance(mode, str) or not isinstance(opaque_id, str) or not opaque_id:
        raise ValueError("CloudItem invalide : mode et id non vides sont requis.")
    return build_download_url(mode, opaque_id)


construire_url = build_url
