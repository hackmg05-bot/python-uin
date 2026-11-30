"""Traitement du soir : relevés, rapport, sauvegarde et journal, sans intervention humaine."""

import argparse
import logging
import os
import shutil
import subprocess
from datetime import datetime
from pathlib import Path

from scolarite.erreurs import ScolariteError, StockageError
from scolarite.fabrique import DOSSIER_DONNEES, VARIABLE_ADRESSE, creer_stockage
from scolarite.fichiers import exporter_releve
from scolarite.registre import Registre
from scolarite.statistiques import produire_rapport

journal = logging.getLogger(__name__)

PREFIXE_SAUVEGARDE = "scolarite_"
FORMAT_JOURNAL = "%(asctime)s %(levelname)-8s %(message)s"
DELAI_PG_DUMP = 120


def configurer_journal(chemin: Path) -> None:
    """Dirige le journal vers un fichier et vers l'écran."""
    chemin.parent.mkdir(parents=True, exist_ok=True)
    logging.basicConfig(
        level=logging.INFO,
        format=FORMAT_JOURNAL,
        datefmt="%Y-%m-%d %H:%M:%S",
        handlers=[
            logging.FileHandler(chemin, encoding="utf-8"),
            logging.StreamHandler(),
        ],
        force=True,
    )


def exporter_releves(registre: Registre, dossier: Path) -> int:
    """Écrit le relevé JSON de chaque étudiant et renvoie le nombre de fichiers écrits."""
    for etudiant in registre.etudiants:
        exporter_releve(dossier, etudiant)
    return len(registre.etudiants)


def exporter_postgres(adresse: str, chemin: Path) -> None:
    """Demande à pg_dump une copie du schéma scolarite dans un fichier SQL."""
    commande = [
        "pg_dump",
        "--dbname",
        adresse,
        "--schema",
        "scolarite",
        "--file",
        str(chemin),
    ]
    try:
        subprocess.run(
            commande, check=True, capture_output=True, text=True, timeout=DELAI_PG_DUMP
        )
    except FileNotFoundError as erreur:
        raise StockageError("La commande pg_dump est introuvable.") from erreur
    except subprocess.TimeoutExpired as erreur:
        raise StockageError(
            f"pg_dump n'a pas répondu en {DELAI_PG_DUMP} secondes."
        ) from erreur
    except subprocess.CalledProcessError as erreur:
        raise StockageError(f"pg_dump a échoué : {erreur.stderr.strip()}") from erreur


def sauvegarder(source: Path, destination: Path, instant: datetime) -> Path:
    """Archive le dossier source dans un fichier zip daté et renvoie son chemin."""
    destination.mkdir(parents=True, exist_ok=True)
    base = destination / f"{PREFIXE_SAUVEGARDE}{instant:%Y%m%d_%H%M%S}"
    shutil.make_archive(str(base), "zip", root_dir=source)
    return base.with_suffix(".zip")


def purger(destination: Path, garder: int) -> list[Path]:
    """Supprime les sauvegardes les plus anciennes et renvoie la liste des fichiers supprimés."""
    archives = sorted(destination.glob(f"{PREFIXE_SAUVEGARDE}*.zip"))
    anciennes = archives[:-garder] if garder > 0 else archives
    for archive in anciennes:
        archive.unlink()
    return anciennes


def executer(options: argparse.Namespace) -> None:
    """Enchaîne les quatre tâches du soir."""
    stockage = creer_stockage(options.stockage)
    registre, anomalies = stockage.charger()
    journal.info(
        "%d étudiants et %d modules chargés", len(registre), len(registre.modules)
    )
    for anomalie in anomalies:
        journal.warning("Ligne ignorée : %s", anomalie)

    nombre = exporter_releves(registre, options.sorties)
    journal.info("%d relevés écrits dans %s", nombre, options.sorties)

    fichiers = produire_rapport(registre, options.rapports)
    journal.info(
        "%d fichiers de rapport écrits dans %s", len(fichiers), options.rapports
    )

    if options.stockage == "postgres":
        exporter_postgres(
            os.environ[VARIABLE_ADRESSE], DOSSIER_DONNEES / "scolarite.sql"
        )
        journal.info("Base PostgreSQL exportée par pg_dump")

    archive = sauvegarder(DOSSIER_DONNEES, options.sauvegardes, datetime.now())
    journal.info("Sauvegarde écrite : %s (%d octets)", archive, archive.stat().st_size)
    for ancienne in purger(options.sauvegardes, options.garder):
        journal.info("Ancienne sauvegarde supprimée : %s", ancienne.name)


def lire_options(arguments: list[str] | None = None) -> argparse.Namespace:
    """Analyse la ligne de commande."""
    analyseur = argparse.ArgumentParser(
        prog="scolarite-nuit",
        description="Traitement du soir : relevés, rapport statistique et sauvegarde.",
    )
    analyseur.add_argument(
        "--stockage",
        choices=["csv", "sqlite", "postgres"],
        default=os.environ.get("SCOLARITE_STOCKAGE", "csv"),
        help="moyen de stockage des données (par défaut : %(default)s)",
    )
    analyseur.add_argument(
        "--sorties", type=Path, default=Path("sorties"), help="dossier des relevés"
    )
    analyseur.add_argument(
        "--rapports", type=Path, default=Path("rapports"), help="dossier du rapport"
    )
    analyseur.add_argument(
        "--sauvegardes",
        type=Path,
        default=Path("sauvegardes"),
        help="dossier des sauvegardes",
    )
    analyseur.add_argument(
        "--garder",
        type=int,
        default=7,
        metavar="N",
        help="nombre de sauvegardes à conserver (7)",
    )
    analyseur.add_argument(
        "--journal",
        type=Path,
        default=Path("journaux/scolarite.log"),
        help="fichier journal",
    )
    return analyseur.parse_args(arguments)


def main(arguments: list[str] | None = None) -> int:
    """Lance le traitement du soir et renvoie 0 en cas de succès, 1 en cas d'échec."""
    options = lire_options(arguments)
    configurer_journal(options.journal)
    journal.info("Début du traitement du soir (stockage : %s)", options.stockage)
    try:
        executer(options)
    except ScolariteError as erreur:
        journal.error("Traitement interrompu : %s", erreur)
        return 1
    except Exception:
        journal.exception("Erreur inattendue")
        return 1
    journal.info("Fin du traitement du soir")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
