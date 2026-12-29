"""Single source of truth for MAEL cloud modes and URL conventions.

Internal QR cloud values use ``/<mode>/<opaque-id>``. Source URLs are
recognized here and normalized to that form by generators. Download URL
formats are also centralized for consumers that resolve CloudItem objects.
"""
from __future__ import annotations

import re
from typing import Final
from urllib.parse import quote, urlencode

# Stable domain mode keys and labels.
CLOUD_MODES: Final[dict[str, str]] = {
    "gd": "Google Drive",
    "nc": "NextCloud",
    "ls": "La Suite Fichiers",
}

# The path prefix embedded in a QR for each cloud mode.
INTERNAL_PREFIXES: Final[dict[str, str]] = {
    mode: f"/{mode}/" for mode in CLOUD_MODES
}
CLOUD_LABEL: Final[str] = "♫ Écoute l'audio"    # À modifier !!! Cette donnée devrait venir de "mode_msg.py" !!!!!

# Google Drive's shareable file URL is the supported source-link format.
# Query/fragment tracking data is intentionally discarded during conversion;
# the opaque Drive file ID is the only value stored in the QR.
SOURCE_URL_RULES: Final[tuple[tuple[str, re.Pattern[str]], ...]] = (
    (
        "gd",
        re.compile(
            r"https?://drive\.google\.com/file/d/([A-Za-z0-9_-]+)(?:/view)?(?:[?#][^\s]*)?",
            re.IGNORECASE,
        ),
    ),
    # La Suite item URLs may include a path after the UUID. Capture only the
    # UUID: any slash suffix is provider navigation data, not part of the ID.
    # Anchoring both ends still requires the exact HTTPS host and item prefix,
    # and disallows query/fragment additions and surrounding unrelated text.
    (
        "ls",
        re.compile(
            r"\Ahttps://fichiers\.numerique\.gouv\.fr/explorer/items/files/"
            r"([0-9A-Fa-f]{8}-[0-9A-Fa-f]{4}-[0-9A-Fa-f]{4}-"
            r"[0-9A-Fa-f]{4}-[0-9A-Fa-f]{12})(?:/[^?#\s]*)?\Z"
        ),
    ),
)


# URL templates used to reconstruct download links from opaque IDs.
# ``None`` means the provider has no generic download URL configured.
DOWNLOAD_URL_TEMPLATES: Final[dict[str, str | None]] = {
    "gd": "https://drive.google.com/uc?export=download&id={id}",
    "nc": None,  # Instance/share-specific URL; no generic endpoint.
    "ls": "https://fichiers.numerique.gouv.fr/api/v1.0/items/{id}/download/",
}




def find_source_url(text: str) -> re.Match[str] | None:
    """Find a supported provider source URL within text, if one is present."""
    for _mode, rule in SOURCE_URL_RULES:
        match = rule.search(text)
        if match:
            return match
    return None


def has_source_url(text: str) -> bool:
    """Return whether text contains a URL supported by the QR generator."""
    return find_source_url(text) is not None


def normalize_source_urls(text: str) -> str:
    """Replace supported source URLs with MAEL's internal cloud prefix/ID."""
    for mode, rule in SOURCE_URL_RULES:
        text = rule.sub(lambda match: INTERNAL_PREFIXES[mode] + match.group(1), text)
    return text


def build_download_url(mode: str, opaque_id: str) -> str:
    """Reconstruct a provider download URL for a cloud mode and opaque ID."""
    template = DOWNLOAD_URL_TEMPLATES.get(mode)
    if mode not in CLOUD_MODES:
        raise ValueError(f"Fournisseur cloud inconnu : {mode!r}")
    if not isinstance(opaque_id, str) or not opaque_id:
        raise ValueError("L'identifiant cloud non vide est requis.")
    if template is None:
        raise NotImplementedError(f"Le fournisseur {mode!r} est réservé mais non configuré.")
    if mode == "ls":
        return template.format(id=quote(opaque_id, safe=""))
    # Query-encode the opaque ID while retaining template parameters.
    base, query = template.split("?", 1)
    values = dict(part.split("=", 1) for part in query.split("&") if "=" in part)
    values["id"] = opaque_id
    return f"{base}?{urlencode(values)}"
