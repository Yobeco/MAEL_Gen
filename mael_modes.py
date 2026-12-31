"""Modes métier MAEL, compatibles avec les chaînes historiques."""
from enum import StrEnum


class Mode(StrEnum):
    'Modes de restitution des contenus QR.'
    LIRE = "lire"
    DICTER = "dicter"
    CACHER = "cacher"
    EPELER = "epeler"
