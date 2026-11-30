"""Lecture et écriture des données de la scolarité dans des fichiers CSV et JSON."""

import csv
import json
from datetime import date
from pathlib import Path

from scolarite.calculs import calculer_moyenne_generale, determiner_mention
from scolarite.donnees import Fiches, Inscription, Notes
from scolarite.erreurs import ScolariteError
from scolarite.registre import chercher_etudiant, enregistrer_note

SEPARATEUR = ";"


def lire_note(texte: str) -> float:
    """Convertit un texte en note ; lève ValueError si ce n'est pas un nombre."""
    try:
        return float(texte.replace(",", "."))
    except ValueError as erreur:
        raise ValueError(f"« {texte} » n'est pas un nombre") from erreur


def charger_etudiants(chemin: Path) -> Fiches:
    """Lit les fiches des étudiants dans un fichier CSV (matricule, nom, filière)."""
    etudiants: Fiches = {}
    with chemin.open(encoding="utf-8", newline="") as fichier:
        for ligne in csv.DictReader(fichier, delimiter=SEPARATEUR):
            etudiants[ligne["matricule"]] = {
                "nom": ligne["nom"],
                "filiere": ligne["filiere"],
            }
    return etudiants


def charger_inscriptions(chemin: Path) -> list[Inscription]:
    """Lit les inscriptions dans un fichier CSV (matricule, module)."""
    with chemin.open(encoding="utf-8", newline="") as fichier:
        return [
            (ligne["matricule"], ligne["module"])
            for ligne in csv.DictReader(fichier, delimiter=SEPARATEUR)
        ]


def charger_notes(chemin: Path, etudiants: Fiches) -> tuple[Notes, list[str]]:
    """Lit les notes dans un fichier CSV (matricule, module, note).

    Renvoie les notes valides et la liste des anomalies rencontrées, une par
    ligne fautive. Une ligne fautive est ignorée ; elle n'arrête pas la lecture.
    """
    notes: Notes = {}
    anomalies: list[str] = []

    with chemin.open(encoding="utf-8", newline="") as fichier:
        lecteur = csv.DictReader(fichier, delimiter=SEPARATEUR)
        for ligne in lecteur:
            try:
                if None in ligne.values():
                    raise ValueError("ligne incomplète")
                note = lire_note(ligne["note"])
                enregistrer_note(
                    etudiants, notes, ligne["matricule"], ligne["module"], note
                )
            except (ValueError, ScolariteError) as erreur:
                anomalies.append(f"{chemin.name}, ligne {lecteur.line_num} : {erreur}")

    return notes, anomalies


def enregistrer_notes(chemin: Path, notes: Notes) -> None:
    """Écrit toutes les notes dans un fichier CSV, en remplaçant son contenu."""
    with chemin.open("w", encoding="utf-8", newline="") as fichier:
        redacteur = csv.writer(fichier, delimiter=SEPARATEUR)
        redacteur.writerow(["matricule", "module", "note"])
        for matricule, notes_etudiant in notes.items():
            for module, note in notes_etudiant.items():
                redacteur.writerow([matricule, module, note])


def exporter_releve(
    dossier: Path, matricule: str, etudiants: Fiches, notes: Notes
) -> Path:
    """Écrit le relevé d'un étudiant dans un fichier JSON et renvoie son chemin.

    Lève MatriculeInconnuError si le matricule n'existe pas.
    """
    fiche = chercher_etudiant(etudiants, matricule)
    notes_etudiant = notes.get(matricule, {})

    releve: dict[str, object] = {
        "matricule": matricule,
        "nom": fiche["nom"],
        "filiere": fiche["filiere"],
        "notes": notes_etudiant,
        "edite_le": date.today().isoformat(),
    }
    if notes_etudiant:
        moyenne = calculer_moyenne_generale(notes_etudiant)
        releve["moyenne_generale"] = round(moyenne, 2)
        releve["mention"] = determiner_mention(moyenne)

    dossier.mkdir(parents=True, exist_ok=True)
    chemin = dossier / f"releve_{matricule}.json"
    with chemin.open("w", encoding="utf-8") as fichier:
        json.dump(releve, fichier, ensure_ascii=False, indent=2)
    return chemin
