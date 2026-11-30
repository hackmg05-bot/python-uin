"""Calendrier des jalons du projet intégrateur."""

from datetime import date, timedelta


def dates_des_jalons(lancement: date) -> dict[str, date]:
    """Renvoie la date du lancement, des trois jalons et de la soutenance."""
    return {
        "Lancement": lancement,
        "Jalon 1": lancement + timedelta(weeks=2),
        "Jalon 2": lancement + timedelta(weeks=4),
        "Jalon 3": lancement + timedelta(weeks=6),
        "Soutenance": lancement + timedelta(weeks=7),
    }


def jours_restants(echeance: date, aujourdhui: date) -> int:
    """Renvoie le nombre de jours entre aujourd'hui et l'échéance."""
    return (echeance - aujourdhui).days
