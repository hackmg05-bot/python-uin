"""Tests du rangement des dépôts."""

from pathlib import Path

from rangement import purger, ranger_depots


def creer(dossier: Path, *noms: str) -> None:
    """Crée des fichiers vides dans un dossier."""
    dossier.mkdir(parents=True, exist_ok=True)
    for nom in noms:
        (dossier / nom).write_text("travail", encoding="utf-8")


def test_les_depots_bien_nommes_sont_ranges_par_matricule(tmp_path: Path) -> None:
    depots = tmp_path / "depots"
    classement = tmp_path / "classement"
    creer(depots, "UIN-2024-0137_tp3.zip", "UIN-2024-0092_tp1.zip", "devoir.zip")

    deplaces, refuses = ranger_depots(depots, classement)

    assert deplaces == 2
    assert refuses == ["devoir.zip"]
    assert (classement / "UIN-2024-0137" / "UIN-2024-0137_tp3.zip").exists()
    assert (depots / "devoir.zip").exists()


def test_la_simulation_ne_deplace_rien(tmp_path: Path) -> None:
    depots = tmp_path / "depots"
    classement = tmp_path / "classement"
    creer(depots, "UIN-2024-0137_tp3.zip")

    deplaces, refuses = ranger_depots(depots, classement, simulation=True)

    assert (deplaces, refuses) == (1, [])
    assert (depots / "UIN-2024-0137_tp3.zip").exists()
    assert not classement.exists()


def test_un_fichier_deja_range_n_est_pas_ecrase(tmp_path: Path) -> None:
    depots = tmp_path / "depots"
    classement = tmp_path / "classement"
    creer(classement / "UIN-2024-0137", "UIN-2024-0137_tp3.zip")
    creer(depots, "UIN-2024-0137_tp3.zip")

    deplaces, refuses = ranger_depots(depots, classement)

    assert (deplaces, refuses) == (0, ["UIN-2024-0137_tp3.zip"])


def test_la_purge_garde_les_archives_les_plus_recentes(tmp_path: Path) -> None:
    creer(
        tmp_path,
        "classement_20261201_220000.zip",
        "classement_20261202_220000.zip",
        "classement_20261203_220000.zip",
        "autre.zip",
    )

    supprimees = purger(tmp_path, 2)

    assert [archive.name for archive in supprimees] == [
        "classement_20261201_220000.zip"
    ]
    assert (tmp_path / "autre.zip").exists()
