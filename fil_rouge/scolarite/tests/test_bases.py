"""Tests de la conservation des données dans une base SQLite ou PostgreSQL."""

import os
import sqlite3
from pathlib import Path

import pytest

from scolarite.bases import StockagePostgres, StockageSQLite
from scolarite.erreurs import StockageError
from scolarite.modeles import EtudiantBoursier
from scolarite.registre import Registre
from scolarite.stockage import Stockage

ADRESSE_DE_TEST = os.environ.get("SCOLARITE_POSTGRES_TEST")


@pytest.fixture
def base(tmp_path: Path, registre: Registre) -> StockageSQLite:
    """Une base SQLite temporaire contenant le registre de la fixture."""
    registre.enregistrer_note("UIN-2024-0137", "Programmation Python", 13.5)
    stockage = StockageSQLite(tmp_path / "scolarite.db")
    stockage.enregistrer_tout(registre)
    return stockage


def verifier_aller_retour(stockage: Stockage, registre: Registre) -> None:
    """Vérifie qu'un registre enregistré puis relu est resté le même."""
    stockage.enregistrer_tout(registre)

    relu, anomalies = stockage.charger()

    assert anomalies == []
    assert relu.etudiants == sorted(registre.etudiants, key=lambda e: e.matricule)
    assert sorted(module.nom for module in relu.modules) == [
        "Programmation Python",
        "SGBDR Oracle",
    ]
    assert isinstance(relu.chercher_etudiant("UIN-2024-0092"), EtudiantBoursier)
    assert len(relu.inscriptions_sans_note()) == len(registre.inscriptions_sans_note())


def test_sqlite_un_registre_enregistre_est_relu_a_l_identique(
    tmp_path: Path, registre: Registre
) -> None:
    verifier_aller_retour(StockageSQLite(tmp_path / "scolarite.db"), registre)


def test_sqlite_les_notes_sont_conservees(base: StockageSQLite) -> None:
    relu, _ = base.charger()

    salima = relu.chercher_etudiant("UIN-2024-0137")
    assert salima.chercher_inscription("Programmation Python").note == 13.5
    assert salima.chercher_inscription("SGBDR Oracle").note is None


def test_sqlite_enregistrer_une_note_ne_modifie_qu_une_ligne(
    base: StockageSQLite, registre: Registre
) -> None:
    registre.enregistrer_note("UIN-2024-0092", "SGBDR Oracle", 11)

    base.enregistrer_note(registre, "UIN-2024-0092", "SGBDR Oracle")

    relu, _ = base.charger()
    assert (
        relu.chercher_etudiant("UIN-2024-0092")
        .chercher_inscription("SGBDR Oracle")
        .note
        == 11
    )
    assert len(relu.inscriptions_sans_note()) == 2


def test_sqlite_enregistrer_deux_fois_ne_cree_pas_de_doublon(
    base: StockageSQLite, registre: Registre
) -> None:
    base.enregistrer_tout(registre)

    relu, _ = base.charger()

    assert len(relu) == 2


def test_sqlite_la_base_refuse_une_note_hors_intervalle(base: StockageSQLite) -> None:
    with (
        sqlite3.connect(base.chemin) as connexion,
        pytest.raises(sqlite3.IntegrityError),
    ):
        connexion.execute("UPDATE evaluer SET note = 25")


def test_sqlite_une_base_absente_leve_une_erreur_de_stockage(tmp_path: Path) -> None:
    with pytest.raises(StockageError, match="introuvable"):
        StockageSQLite(tmp_path / "absente.db").charger()


@pytest.mark.skipif(ADRESSE_DE_TEST is None, reason="aucun serveur PostgreSQL de test")
def test_postgres_un_registre_enregistre_est_relu_a_l_identique(
    registre: Registre,
) -> None:
    assert ADRESSE_DE_TEST is not None
    verifier_aller_retour(StockagePostgres(ADRESSE_DE_TEST), registre)


def test_postgres_un_serveur_injoignable_leve_une_erreur_de_stockage() -> None:
    stockage = StockagePostgres(
        "postgresql://personne@localhost:1/aucune?connect_timeout=1"
    )

    with pytest.raises(StockageError, match="Connexion"):
        stockage.charger()
