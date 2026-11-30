"""Lecture et écriture des données de la scolarité dans des fichiers CSV et JSON."""

import csv
import json
from datetime import date
from pathlib import Path

from scolarite.erreurs import ScolariteError, StockageError
from scolarite.modeles import Bourse, Etudiant, EtudiantBoursier, Module
from scolarite.registre import Registre
from scolarite.stockage import Stockage

SEPARATEUR = ";"


def lire_note(texte: str) -> float:
    """Convertit un texte en note ; lève ValueError si ce n'est pas un nombre."""
    try:
        return float(texte.replace(",", "."))
    except ValueError as erreur:
        raise ValueError(f"« {texte} » n'est pas un nombre") from erreur


def lire_lignes(chemin: Path) -> list[tuple[int, dict[str, str]]]:
    """Renvoie les lignes d'un fichier CSV, chacune avec son numéro dans le fichier.

    Lève StockageError si le fichier n'existe pas.
    """
    try:
        with chemin.open(encoding="utf-8", newline="") as fichier:
            lecteur = csv.DictReader(fichier, delimiter=SEPARATEUR)
            return [(lecteur.line_num, ligne) for ligne in lecteur]
    except FileNotFoundError as erreur:
        raise StockageError(f"Fichier de données introuvable : {chemin}") from erreur


def ecrire_lignes(chemin: Path, titres: list[str], lignes: list[list[object]]) -> None:
    """Écrit un fichier CSV : la ligne de titres, puis les lignes de données."""
    with chemin.open("w", encoding="utf-8", newline="") as fichier:
        redacteur = csv.writer(fichier, delimiter=SEPARATEUR)
        redacteur.writerow(titres)
        redacteur.writerows(lignes)


def creer_etudiant(ligne: dict[str, str]) -> Etudiant:
    """Crée un étudiant, boursier ou non, à partir d'une ligne du fichier."""
    if ligne["organisme"]:
        bourse = Bourse(ligne["organisme"], int(ligne["taux"]))
        return EtudiantBoursier(
            ligne["matricule"], ligne["nom"], ligne["filiere"], bourse
        )
    return Etudiant(ligne["matricule"], ligne["nom"], ligne["filiere"])


class StockageCSV(Stockage):
    """Conserve les données de la scolarité dans quatre fichiers CSV d'un dossier."""

    def __init__(self, dossier: Path) -> None:
        self.dossier = dossier

    def charger(self) -> tuple[Registre, list[str]]:
        """Construit le registre à partir des fichiers CSV.
        Une ligne fautive est ignorée et signalée ; elle n'arrête pas le chargement.
        """
        registre = Registre()
        anomalies: list[str] = []

        for _, ligne in lire_lignes(self.dossier / "modules.csv"):
            registre.ajouter_module(Module(ligne["nom"], int(ligne["coefficient"])))

        for _, ligne in lire_lignes(self.dossier / "etudiants.csv"):
            registre.ajouter_etudiant(creer_etudiant(ligne))

        for numero, ligne in lire_lignes(self.dossier / "inscriptions.csv"):
            try:
                registre.inscrire(ligne["matricule"], ligne["module"])
            except ScolariteError as erreur:
                anomalies.append(f"inscriptions.csv, ligne {numero} : {erreur}")

        for numero, ligne in lire_lignes(self.dossier / "notes.csv"):
            try:
                if None in ligne.values():
                    raise ValueError("ligne incomplète")
                note = lire_note(ligne["note"])
                registre.enregistrer_note(ligne["matricule"], ligne["module"], note)
            except (ValueError, ScolariteError) as erreur:
                anomalies.append(f"notes.csv, ligne {numero} : {erreur}")

        return registre, anomalies

    def enregistrer_tout(self, registre: Registre) -> None:
        """Écrit les quatre fichiers CSV à partir du registre."""
        self.dossier.mkdir(parents=True, exist_ok=True)
        ecrire_lignes(
            self.dossier / "modules.csv",
            ["nom", "coefficient"],
            [[module.nom, module.coefficient] for module in registre.modules],
        )

        etudiants: list[list[object]] = []
        inscriptions: list[list[object]] = []
        for etudiant in registre.etudiants:
            ligne: list[object] = [
                etudiant.matricule,
                etudiant.nom,
                etudiant.filiere,
                "",
                "",
            ]
            if isinstance(etudiant, EtudiantBoursier):
                ligne[3:] = [etudiant.bourse.organisme, etudiant.bourse.taux]
            etudiants.append(ligne)
            for inscription in etudiant.inscriptions:
                inscriptions.append([etudiant.matricule, inscription.module.nom])

        titres = ["matricule", "nom", "filiere", "organisme", "taux"]
        ecrire_lignes(self.dossier / "etudiants.csv", titres, etudiants)
        ecrire_lignes(
            self.dossier / "inscriptions.csv", ["matricule", "module"], inscriptions
        )
        self._ecrire_notes(registre)

    def enregistrer_note(
        self, registre: Registre, matricule: str, nom_module: str
    ) -> None:
        """Récrit le fichier notes.csv en entier : un fichier CSV ne se modifie pas sur place."""
        self._ecrire_notes(registre)

    def _ecrire_notes(self, registre: Registre) -> None:
        """Écrit toutes les notes du registre dans le fichier notes.csv."""
        notes: list[list[object]] = [
            [etudiant.matricule, inscription.module.nom, inscription.note]
            for etudiant in registre.etudiants
            for inscription in etudiant.inscriptions
            if inscription.note is not None
        ]
        ecrire_lignes(
            self.dossier / "notes.csv", ["matricule", "module", "note"], notes
        )


def exporter_releve(dossier: Path, etudiant: Etudiant) -> Path:
    """Écrit le relevé de l'étudiant dans un fichier JSON et renvoie son chemin."""
    moyenne = etudiant.moyenne_generale
    releve: dict[str, object] = {
        "matricule": etudiant.matricule,
        "nom": etudiant.nom,
        "filiere": etudiant.filiere,
        "notes": {
            inscription.module.nom: inscription.note
            for inscription in etudiant.inscriptions
        },
        "moyenne_generale": None if moyenne is None else round(moyenne, 2),
        "mention": etudiant.mention,
        "decision": etudiant.decision,
        "frais_de_scolarite": etudiant.calculer_frais(),
        "edite_le": date.today().isoformat(),
    }

    dossier.mkdir(parents=True, exist_ok=True)
    chemin = dossier / f"releve_{etudiant.matricule}.json"
    with chemin.open("w", encoding="utf-8") as fichier:
        json.dump(releve, fichier, ensure_ascii=False, indent=2)
    return chemin
