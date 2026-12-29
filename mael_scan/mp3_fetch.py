"""Construction d'URL et téléchargement de MP3 cloud, sans lecture."""
from __future__ import annotations

import logging
import os
import tempfile
from pathlib import Path
from typing import Any, Callable
from urllib.request import Request, urlopen

from . import build_url
from verif_pdf.qr_dto import CloudItem

logger = logging.getLogger(__name__)


def _valid_mp3(path: str | os.PathLike[str]) -> bool:
    """Decode the candidate with the same MP3 decoder used by playback."""
    try:
        import miniaudio
        decoded = miniaudio.decode_file(str(path))
        return decoded.num_frames > 0 and decoded.nchannels > 0
    except Exception:
        # Miniaudio versions report malformed files using varying exceptions.
        # An unavailable decoder is also a validation failure, never a success.
        return False


class Mp3Fetch:
    """Télécharge un CloudItem vers un fichier MP3 temporaire."""

    DEFAULT_MAX_DOWNLOAD_BYTES = 100 * 1024 * 1024

    def __init__(self, *, timeout: float = 30.0,
                 max_download_bytes: int = DEFAULT_MAX_DOWNLOAD_BYTES,
                 opener: Callable[..., Any] | None = None,
                 on_download_start: Callable[[], None] | None = None,
                 on_download_end: Callable[[], None] | None = None) -> None:
        self.timeout = timeout
        self.max_download_bytes = max_download_bytes
        self._opener = opener or urlopen
        self.on_download_start = on_download_start
        self.on_download_end = on_download_end

    def _download_uc(self, url: str, path: str) -> None:
        request = Request(url, headers={"User-Agent": "MAEL-Scan/1.0"})
        size = 0
        with open(path, "wb") as output:
            with self._opener(request, timeout=self.timeout) as response:
                length = response.headers.get("Content-Length")
                if length and int(length) > self.max_download_bytes:
                    raise ValueError(f"Fichier MP3 trop volumineux (limite {self.max_download_bytes} octets).")
                while True:
                    chunk = response.read(min(64 * 1024, self.max_download_bytes - size + 1))
                    if not chunk:
                        break
                    size += len(chunk)
                    if size > self.max_download_bytes:
                        raise ValueError(f"Fichier MP3 trop volumineux (limite {self.max_download_bytes} octets).")
                    output.write(chunk)

    def _download_gdown(self, cloud_item: CloudItem, path: str) -> None:
        # Lazy import keeps non-Drive providers and normal module imports independent.
        import gdown

        result = gdown.download(
            url=f"https://drive.google.com/uc?id={cloud_item.id}",
            output=path,
            quiet=True,
        )
        if not result or not Path(path).is_file():
            raise OSError("gdown n’a pas réussi à télécharger le fichier Google Drive.")
        if Path(path).stat().st_size > self.max_download_bytes:
            raise ValueError(f"Fichier MP3 trop volumineux (limite {self.max_download_bytes} octets).")

    def fetch(self, cloud_item: CloudItem) -> str:
        """Télécharge, vérifie le MP3 puis renvoie le chemin temporaire."""
        if not isinstance(cloud_item, CloudItem):
            raise TypeError("fetch attend un CloudItem.")
        url = build_url.build_url(cloud_item)
        temporary: str | None = None
        started = False
        try:
            if self.on_download_start:
                self.on_download_start()
            started = True
            fd, temporary = tempfile.mkstemp(prefix="mael_cloud_", suffix=".mp3")
            os.close(fd)
            try:
                self._download_uc(url, temporary)
                # raise RuntimeError("Temporary /uc bypass")    # À mettre à la place de "self._download_uc(url, temporary)" pour tester "gdown"

                if not _valid_mp3(temporary):
                    raise ValueError("La réponse /uc n’est pas un fichier MP3 valide.")
            except Exception as uc_error:
                # Never leave partial or HTML responses behind before trying fallback.
                Path(temporary).unlink(missing_ok=True)
                if cloud_item.mode != "gd":
                    raise
                try:
                    self._download_gdown(cloud_item, temporary)
                    if not _valid_mp3(temporary):
                        raise ValueError("Le résultat de gdown n’est pas un fichier MP3 valide.")
                except Exception as fallback_error:
                    Path(temporary).unlink(missing_ok=True)
                    raise fallback_error from uc_error
                print("Téléchargement MP3 réussi via gdown.")
            else:
                print("Téléchargement MP3 réussi via /uc.")
            return temporary
        except Exception:
            if temporary and Path(temporary).exists():
                Path(temporary).unlink()
            raise
        finally:
            if started and self.on_download_end:
                try:
                    self.on_download_end()
                except Exception:
                    logger.exception("Erreur du callback de fin de téléchargement MP3.")
