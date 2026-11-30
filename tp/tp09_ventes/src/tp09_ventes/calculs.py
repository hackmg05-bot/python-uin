"""Calculs sur les ventes, sans lecture ni écriture."""

from tp09_ventes.lecture import Vente


def chiffre_par_article(ventes: list[Vente]) -> dict[str, int]:
    """Renvoie le montant total vendu pour chaque article."""
    chiffres: dict[str, int] = {}
    for _, _, article, quantite, prix in ventes:
        chiffres[article] = chiffres.get(article, 0) + quantite * prix
    return chiffres


def chiffre_par_client(ventes: list[Vente]) -> dict[str, int]:
    """Renvoie le montant total dépensé par chaque client."""
    chiffres: dict[str, int] = {}
    for _, client, _, quantite, prix in ventes:
        chiffres[client] = chiffres.get(client, 0) + quantite * prix
    return chiffres


def chiffre_par_jour(ventes: list[Vente]) -> dict[str, int]:
    """Renvoie le montant total vendu chaque jour."""
    chiffres: dict[str, int] = {}
    for jour, _, _, quantite, prix in ventes:
        chiffres[jour] = chiffres.get(jour, 0) + quantite * prix
    return chiffres
