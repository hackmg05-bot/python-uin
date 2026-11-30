"""Point d'entrée de l'application de scolarité : le menu principal."""

import sys
from pathlib import Path

from scolarite.affichage import (
    afficher_classement,
    afficher_controle,
    afficher_entete,
    afficher_filieres,
    afficher_releve,
)
from scolarite.donnees import Fiches, Notes
from scolarite.erreurs import ScolariteError
from scolarite.fichiers import (
    charger_etudiants,
    charger_inscriptions,
    charger_notes,
    enregistrer_notes,
    exporter_releve,
)
from scolarite.registre import enregistrer_note
from scolarite.saisie import saisir_reel

DOSSIER_DONNEES = Path("donnees")
DOSSIER_SORTIES = Path("sorties")
FICHIER_ETUDIANTS = DOSSIER_DONNEES / "etudiants.csv"
FICHIER_INSCRIPTIONS = DOSSIER_DONNEES / "inscriptions.csv"
FICHIER_NOTES = DOSSIER_DONNEES / "notes.csv"


def saisir_et_enregistrer_note(etudiants: Fiches, notes: Notes) -> None:
    """Demande un matricule, un module et une note, puis enregistre la note."""
    matricule = input("Matricule : ").strip().upper()
    module = input("Module : ").strip()
    note = saisir_reel("Note : ")
    enregistrer_note(etudiants, notes, matricule, module, note)
    enregistrer_notes(FICHIER_NOTES, notes)
    print(
        f"Note enregistrée : {note:.2f} en {module} pour {etudiants[matricule]['nom']}."
    )


def main() -> None:
    """Charge les données, affiche le menu et exécute les choix de l'utilisateur."""
    try:
        etudiants = charger_etudiants(FICHIER_ETUDIANTS)
        inscriptions = charger_inscriptions(FICHIER_INSCRIPTIONS)
        notes, anomalies = charger_notes(FICHIER_NOTES, etudiants)
    except FileNotFoundError as erreur:
        print(f"Fichier de données introuvable : {erreur.filename}")
        print("Lancez l'application depuis le dossier du projet.")
        sys.exit(1)

    afficher_entete()
    print(f"{len(etudiants)} étudiants et {len(inscriptions)} inscriptions chargés.")
    if anomalies:
        print(f"{len(anomalies)} ligne(s) ignorée(s) dans le fichier des notes :")
        for anomalie in anomalies:
            print(f"  {anomalie}")

    while True:
        print()
        print("1. Relevé de notes d'un étudiant")
        print("2. Classement général")
        print("3. Étudiants par filière")
        print("4. Contrôle des inscriptions")
        print("5. Enregistrer une note")
        print("6. Exporter un relevé en JSON")
        print("0. Quitter")

        try:
            choix = input("Votre choix : ").strip()
            match choix:
                case "1":
                    matricule = input("Matricule : ").strip().upper()
                    afficher_releve(matricule, etudiants, notes)
                case "2":
                    afficher_classement(etudiants, notes)
                case "3":
                    afficher_filieres(etudiants)
                case "4":
                    afficher_controle(inscriptions, etudiants, notes)
                case "5":
                    saisir_et_enregistrer_note(etudiants, notes)
                case "6":
                    matricule = input("Matricule : ").strip().upper()
                    chemin = exporter_releve(
                        DOSSIER_SORTIES, matricule, etudiants, notes
                    )
                    print(f"Relevé écrit dans {chemin}")
                case "0":
                    print("Fin du programme. Jazakoumoullahou Khayran !")
                    break
                case _:
                    print("Choix invalide : tapez un chiffre de 0 à 6.")
        except ScolariteError as erreur:
            print(f"Opération refusée : {erreur}")
        except KeyboardInterrupt:
            print()
            print("Programme interrompu au clavier.")
            break


if __name__ == "__main__":
    main()
