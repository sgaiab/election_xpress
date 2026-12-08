"""Couche des sources : chaque module transforme des fichiers locaux en objets Document.

Aucune source ne fait d'appel réseau : la collecte (téléchargement) est une étape séparée,
lancée à la main, et les fichiers sont lus depuis le disque.
"""

from .base import Document

__all__ = ["Document"]
