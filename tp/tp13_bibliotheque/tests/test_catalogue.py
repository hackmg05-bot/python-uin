"""Tests du catalogue SQLite, sur une base en mémoire."""

import sqlite3

import pytest

from tp13_bibliotheque.erreurs import (
    LivreDejaEmprunteError,
    LivreInconnuError,
    LivreNonEmprunteError,
)
from tp13_bibliotheque.stockage_sqlite import Catalogue


@pytest.fixture
def catalogue() -> Catalogue:
    """Un catalogue en mémoire contenant trois livres, d'identifiants 1, 2 et 3."""
    catalogue = Catalogue(sqlite3.connect(":memory:"))
    catalogue.creer_tables()
    catalogue.ajouter_livre("Apprendre Python", "Swinnen")
    catalogue.ajouter_livre("Bases de données relationnelles", "Gardarin")
    catalogue.ajouter_livre("Algorithmique", "Cormen")
    return catalogue


def test_ajouter_un_livre_renvoie_l_identifiant_attribue(catalogue: Catalogue) -> None:
    livre = catalogue.ajouter_livre("Réseaux", "Tanenbaum")

    assert livre.identifiant == 4


def test_chercher_trouve_dans_le_titre_et_l_auteur(catalogue: Catalogue) -> None:
    assert [livre.titre for livre in catalogue.chercher_livres("python")] == [
        "Apprendre Python"
    ]
    assert [livre.auteur for livre in catalogue.chercher_livres("cormen")] == ["Cormen"]


def test_un_livre_emprunte_ne_peut_pas_l_etre_une_seconde_fois(
    catalogue: Catalogue,
) -> None:
    catalogue.emprunter(1, "UIN-2024-0137", "2026-11-02")

    with pytest.raises(LivreDejaEmprunteError):
        catalogue.emprunter(1, "UIN-2024-0092", "2026-11-03")


def test_un_emprunt_refuse_ne_laisse_aucune_trace(catalogue: Catalogue) -> None:
    catalogue.emprunter(1, "UIN-2024-0137", "2026-11-02")

    with pytest.raises(LivreDejaEmprunteError):
        catalogue.emprunter(1, "UIN-2024-0092", "2026-11-03")

    empruntes = catalogue.livres_empruntes()
    assert len(empruntes) == 1
    assert empruntes[0][1].matricule == "UIN-2024-0137"


def test_un_livre_rendu_peut_etre_emprunte_de_nouveau(catalogue: Catalogue) -> None:
    catalogue.emprunter(2, "UIN-2024-0137", "2026-11-02")
    catalogue.rendre(2, "2026-11-09")

    catalogue.emprunter(2, "UIN-2024-0092", "2026-11-10")

    assert catalogue.livres_empruntes()[0][1].matricule == "UIN-2024-0092"


def test_emprunter_un_livre_inconnu_est_refuse(catalogue: Catalogue) -> None:
    with pytest.raises(LivreInconnuError):
        catalogue.emprunter(99, "UIN-2024-0137", "2026-11-02")


def test_rendre_un_livre_qui_n_est_pas_sorti_est_refuse(catalogue: Catalogue) -> None:
    with pytest.raises(LivreNonEmprunteError):
        catalogue.rendre(3, "2026-11-02")


def test_les_emprunts_sont_comptes_par_auteur(catalogue: Catalogue) -> None:
    catalogue.emprunter(1, "UIN-2024-0137", "2026-11-02")
    catalogue.rendre(1, "2026-11-05")
    catalogue.emprunter(1, "UIN-2024-0092", "2026-11-06")
    catalogue.emprunter(3, "UIN-2024-0021", "2026-11-06")

    assert catalogue.compter_emprunts_par_auteur() == {"Cormen": 1, "Swinnen": 2}
