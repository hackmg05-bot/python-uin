"""Rangement des dépôts, sauvegarde et vérification des équipements."""

import csv
import shutil
import subprocess
import sys
import zipfile
from datetime import datetime
from pathlib import Path

PREFIXE_SAUVEGARDE = "classement_"


def extraire_matricule(nom: str) -> str | None:
    """Renvoie le matricule d'un nom de la forme UIN-2024-0137_tp3.zip, ou None."""
    matricule = nom[:13]
    if (
        len(nom) > 18
        and nom[13] == "_"
        and nom.endswith(".zip")
        and matricule.startswith("UIN-")
        and matricule[4:8].isdigit()
        and matricule[8] == "-"
        and matricule[9:13].isdigit()
    ):
        return matricule
    return None


def ranger_depots(
    depots: Path, classement: Path, simulation: bool = False
) -> tuple[int, list[str]]:
    """Déplace chaque dépôt bien nommé dans classement/<matricule>/.

    Les fichiers mal nommés, ou dont le nom existe déjà dans le classement,
    restent sur place. Renvoie le nombre de fichiers déplacés et la liste des
    fichiers refusés. En simulation, rien n'est déplacé.
    """
    deplaces = 0
    refuses: list[str] = []
    for fichier in sorted(depots.iterdir()):
        if not fichier.is_file():
            continue
        matricule = extraire_matricule(fichier.name)
        destination = classement / str(matricule) / fichier.name
        if matricule is None or destination.exists():
            refuses.append(fichier.name)
            continue
        if not simulation:
            destination.parent.mkdir(parents=True, exist_ok=True)
            shutil.move(fichier, destination)
        deplaces += 1
    return deplaces, refuses


def sauvegarder(source: Path, destination: Path, instant: datetime) -> Path:
    """Écrit une archive zip datée du dossier source et renvoie son chemin."""
    destination.mkdir(parents=True, exist_ok=True)
    archive = destination / f"{PREFIXE_SAUVEGARDE}{instant:%Y%m%d_%H%M%S}.zip"
    with zipfile.ZipFile(archive, "w", zipfile.ZIP_DEFLATED) as zip_:
        for fichier in sorted(source.rglob("*")):
            if fichier.is_file():
                zip_.write(fichier, fichier.relative_to(source))
    return archive


def purger(destination: Path, garder: int) -> list[Path]:
    """Garde les archives les plus récentes et supprime les autres ; renvoie les supprimées."""
    archives = sorted(destination.glob(f"{PREFIXE_SAUVEGARDE}*.zip"))
    a_supprimer = archives[:-garder] if garder > 0 else archives
    for archive in a_supprimer:
        archive.unlink()
    return a_supprimer


def repond_au_ping(adresse: str, delai: int = 2) -> bool:
    """Envoie un seul ping à l'adresse et indique si elle a répondu."""
    option = "-n" if sys.platform.startswith("win") else "-c"
    try:
        resultat = subprocess.run(
            ["ping", option, "1", adresse],
            capture_output=True,
            timeout=delai + 3,
            check=False,
        )
    except subprocess.TimeoutExpired:
        return False
    except FileNotFoundError:
        return False
    return resultat.returncode == 0


def lire_equipements(chemin: Path) -> list[tuple[str, str]]:
    """Lit les couples (nom, adresse) dans un fichier CSV."""
    with chemin.open(encoding="utf-8", newline="") as fichier:
        return [
            (ligne["nom"], ligne["adresse"])
            for ligne in csv.DictReader(fichier, delimiter=";")
        ]
