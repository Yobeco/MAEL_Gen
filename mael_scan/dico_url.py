"""Construction des URL d’accès aux fichiers audio hébergés sur un cloud."""
from __future__ import annotations

from typing import Any
from urllib.parse import quote, urlencode

# Les fournisseurs non implémentés sont documentés en section B-2 du projet.
# La Suite Fichiers expose ici un endpoint public de téléchargement direct.
# --> Reconstruire l’URL de téléchargement d’un fichier audio à partir d’un "CloudItem" (IDopaque)
FOURNISSEURS: dict[str, dict[str, str] | None] = {
    # Syntaxe lien vers fichier partagé > https://drive.google.com/file/d/1Qobv778M2ioidA_2Cnjv2lD8BbE2ovtB/view?usp=drive_link
    "gd": {"nom": "Google Drive", "url": "https://drive.google.com/uc?export=download&id={id}"},
    # Syntaxe lien vers fichier partagé >      https://fichiers.numerique.gouv.fr/explorer/items/files/<IDopaque>
    "ls": {"nom": "La Suite Fichiers", "url": "https://fichiers.numerique.gouv.fr/api/v1.0/items/{id}/download/"},
    # "nc": None,  # NextCloud : URL directe dépendante de l’instance / partage.
}


def build_url(cloud_item: Any) -> str:
    """Reconstruit l’URL du fichier à partir d’un CloudItem (`mode`, `id`).

    L’identifiant du QR est conservé opaque et encodé selon le format du fournisseur.
    """
    mode = getattr(cloud_item, "mode", None)
    opaque_id = getattr(cloud_item, "id", None)
    if not isinstance(mode, str) or not isinstance(opaque_id, str) or not opaque_id:
        raise ValueError("CloudItem invalide : mode et id non vides sont requis.")
    fournisseur = FOURNISSEURS.get(mode)
    if fournisseur is None:
        if mode == "nc":
            raise NotImplementedError(f"Le fournisseur {mode!r} est réservé mais non configuré.")
        raise ValueError(f"Fournisseur cloud inconnu : {mode!r}")
    template = fournisseur["url"]
    if mode == "ls":
        # L’UUID occupe un seul segment de chemin sur l’API La Suite Fichiers.
        return template.format(id=quote(opaque_id, safe=""))
    # Utiliser urlencode pour préserver l’ID opaque dans le paramètre `id`.
    if "?" not in template:
        return template.format(id=opaque_id)
    base, query = template.split("?", 1)
    values = dict(part.split("=", 1) for part in query.split("&") if "=" in part)
    values["id"] = opaque_id
    return f"{base}?{urlencode(values)}"


# Alias francophone pratique, tout en conservant le nom public build_url.
construire_url = build_url
