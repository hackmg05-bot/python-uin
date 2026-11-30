"""Tests des statistiques calculées avec pandas."""

from pathlib import Path

import pandas as pd
import pytest

from scolarite.registre import Registre
from scolarite.statistiques import (
    moyennes_generales,
    produire_rapport,
    statistiques_par_filiere,
    statistiques_par_module,
    tableau_des_notes,
)


@pytest.fixture
def registre_note(registre: Registre) -> Registre:
    """Le registre commun, avec trois notes sur quatre inscriptions."""
    registre.enregistrer_note("UIN-2024-0137", "Programmation Python", 13.5)
    registre.enregistrer_note("UIN-2024-0137", "SGBDR Oracle", 12)
    registre.enregistrer_note("UIN-2024-0092", "Programmation Python", 9.3)
    return registre


def test_le_tableau_a_une_ligne_par_inscription(registre_note: Registre) -> None:
    notes = tableau_des_notes(registre_note)

    assert len(notes) == 4
    assert list(notes.columns) == [
        "matricule",
        "nom",
        "filiere",
        "module",
        "coefficient",
        "note",
    ]


def test_une_note_absente_est_une_valeur_manquante(registre_note: Registre) -> None:
    notes = tableau_des_notes(registre_note)

    assert notes["note"].isna().sum() == 1


def test_un_registre_vide_donne_un_tableau_vide() -> None:
    notes = tableau_des_notes(Registre())

    assert notes.empty
    assert statistiques_par_module(notes).empty


def test_les_statistiques_par_module_ignorent_les_notes_absentes(
    registre_note: Registre,
) -> None:
    statistiques = statistiques_par_module(tableau_des_notes(registre_note))

    oracle = statistiques.loc["SGBDR Oracle"]
    assert oracle["inscrits"] == 2
    assert oracle["notes"] == 1
    assert oracle["moyenne"] == pytest.approx(12)


def test_le_taux_de_reussite_est_un_pourcentage(registre_note: Registre) -> None:
    statistiques = statistiques_par_module(tableau_des_notes(registre_note))

    assert statistiques.loc["Programmation Python", "taux"] == pytest.approx(50)
    assert statistiques.loc["SGBDR Oracle", "taux"] == pytest.approx(100)


def test_pandas_et_les_classes_calculent_les_memes_moyennes(
    registre_note: Registre,
) -> None:
    moyennes = moyennes_generales(tableau_des_notes(registre_note)).set_index(
        "matricule"
    )

    for etudiant in registre_note.etudiants:
        assert moyennes.loc[etudiant.matricule, "moyenne"] == pytest.approx(
            etudiant.moyenne_generale
        )


def test_les_statistiques_par_filiere_comptent_les_validations(
    registre_note: Registre,
) -> None:
    statistiques = statistiques_par_filiere(tableau_des_notes(registre_note))

    assert statistiques.loc["Informatique", "valides"] == 1
    assert statistiques.loc["Télécommunications", "valides"] == 0


def test_le_rapport_ecrit_deux_tableaux_et_deux_graphiques(
    registre_note: Registre, tmp_path: Path
) -> None:
    chemins = produire_rapport(registre_note, tmp_path / "rapports")

    assert [chemin.suffix for chemin in chemins] == [".csv", ".csv", ".png", ".png"]
    assert all(chemin.stat().st_size > 0 for chemin in chemins)
    relu = pd.read_csv(chemins[0], sep=";", index_col="module")
    assert relu.loc["Programmation Python", "moyenne"] == pytest.approx(11.4)


def test_sans_aucune_note_le_rapport_se_limite_aux_tableaux(
    registre: Registre, tmp_path: Path
) -> None:
    chemins = produire_rapport(registre, tmp_path)

    assert [chemin.suffix for chemin in chemins] == [".csv", ".csv"]
