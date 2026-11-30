"""Tests du traitement du soir."""

import zipfile
from datetime import datetime
from pathlib import Path

import pytest

from scolarite.erreurs import StockageError
from scolarite.fichiers import StockageCSV
from scolarite.nuit import (
    exporter_postgres,
    exporter_releves,
    lire_options,
    main,
    purger,
    sauvegarder,
)
from scolarite.registre import Registre


@pytest.fixture
def projet(registre: Registre, tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> Path:
    """Un dossier de projet temporaire, devenu dossier courant, avec ses données et une note."""
    monkeypatch.chdir(tmp_path)
    monkeypatch.delenv("SCOLARITE_STOCKAGE", raising=False)
    registre.enregistrer_note("UIN-2024-0137", "Programmation Python", 13.5)
    StockageCSV(Path("donnees")).enregistrer_tout(registre)
    return tmp_path


def test_les_options_ont_des_valeurs_par_defaut(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    monkeypatch.delenv("SCOLARITE_STOCKAGE", raising=False)

    options = lire_options([])

    assert options.stockage == "csv"
    assert options.garder == 7
    assert options.sauvegardes == Path("sauvegardes")


def test_un_stockage_inconnu_est_refuse_par_la_ligne_de_commande() -> None:
    with pytest.raises(SystemExit):
        lire_options(["--stockage", "excel"])


def test_un_releve_est_ecrit_par_etudiant(registre: Registre, tmp_path: Path) -> None:
    nombre = exporter_releves(registre, tmp_path)

    assert nombre == 2
    assert len(list(tmp_path.glob("*.json"))) == 2


def test_la_sauvegarde_contient_les_fichiers_du_dossier(tmp_path: Path) -> None:
    source = tmp_path / "donnees"
    source.mkdir()
    (source / "notes.csv").write_text("matricule;module;note\n", encoding="utf-8")

    archive = sauvegarder(
        source, tmp_path / "sauvegardes", datetime(2026, 12, 1, 22, 30)
    )

    assert archive.name == "scolarite_20261201_223000.zip"
    with zipfile.ZipFile(archive) as contenu:
        assert contenu.namelist() == ["notes.csv"]


def test_la_purge_garde_les_sauvegardes_les_plus_recentes(tmp_path: Path) -> None:
    for jour in range(1, 6):
        (tmp_path / f"scolarite_2026120{jour}_223000.zip").touch()
    (tmp_path / "autre_fichier.txt").touch()

    supprimees = purger(tmp_path, garder=2)

    assert [fichier.name for fichier in supprimees] == [
        "scolarite_20261201_223000.zip",
        "scolarite_20261202_223000.zip",
        "scolarite_20261203_223000.zip",
    ]
    assert len(list(tmp_path.iterdir())) == 3


def test_sans_pg_dump_l_export_leve_une_erreur_de_stockage(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    monkeypatch.setenv("PATH", str(tmp_path))

    with pytest.raises(StockageError, match="pg_dump est introuvable"):
        exporter_postgres(
            "postgresql://personne@localhost/rien", tmp_path / "copie.sql"
        )


def test_le_traitement_complet_reussit_et_tient_son_journal(projet: Path) -> None:
    code = main(["--garder", "3"])

    assert code == 0
    assert len(list((projet / "sorties").glob("*.json"))) == 2
    assert (projet / "rapports" / "moyennes_par_module.png").exists()
    assert len(list((projet / "sauvegardes").glob("scolarite_*.zip"))) == 1
    journal = (projet / "journaux" / "scolarite.log").read_text(encoding="utf-8")
    assert "Début du traitement du soir" in journal
    assert "Fin du traitement du soir" in journal


def test_sans_donnees_le_traitement_echoue_et_le_dit(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    monkeypatch.chdir(tmp_path)

    code = main(["--stockage", "csv"])

    assert code == 1
    journal = (tmp_path / "journaux" / "scolarite.log").read_text(encoding="utf-8")
    assert "ERROR" in journal
    assert "Traitement interrompu" in journal
