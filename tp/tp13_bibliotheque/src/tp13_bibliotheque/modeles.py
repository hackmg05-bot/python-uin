"""Les livres et les emprunts de la bibliothèque."""

from dataclasses import dataclass


@dataclass(frozen=True)
class Livre:
    """Un livre du catalogue."""

    identifiant: int
    titre: str
    auteur: str


@dataclass(frozen=True)
class Emprunt:
    """L'emprunt d'un livre ; les dates sont au format ISO (AAAA-MM-JJ)."""

    identifiant_livre: int
    matricule: str
    date_emprunt: str
    date_retour: str | None = None
