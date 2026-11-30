"""Point d'entrée de l'application de scolarité : le menu principal."""

from scolarite.affichage import (
    afficher_classement,
    afficher_controle,
    afficher_entete,
    afficher_filieres,
    afficher_releve,
)
from scolarite.donnees import (
    creer_etudiants_exemple,
    creer_inscriptions_exemple,
    creer_notes_exemple,
)


def main() -> None:
    """Affiche le menu et exécute les choix de l'utilisateur."""
    etudiants = creer_etudiants_exemple()
    notes = creer_notes_exemple()
    inscriptions = creer_inscriptions_exemple(etudiants)
    afficher_entete()

    while True:
        print()
        print("1. Relevé de notes d'un étudiant")
        print("2. Classement général")
        print("3. Étudiants par filière")
        print("4. Contrôle des inscriptions")
        print("0. Quitter")
        choix = input("Votre choix : ").strip()

        match choix:
            case "1":
                matricule = input("Matricule : ").strip().upper()
                if matricule in etudiants:
                    afficher_releve(matricule, etudiants, notes)
                else:
                    print(f"Aucun étudiant ne porte le matricule {matricule}.")
            case "2":
                afficher_classement(etudiants, notes)
            case "3":
                afficher_filieres(etudiants)
            case "4":
                afficher_controle(inscriptions, etudiants, notes)
            case "0":
                print("Fin du programme. Jazakoumoullahou Khayran !")
                break
            case _:
                print("Choix invalide : tapez un chiffre de 0 à 4.")


if __name__ == "__main__":
    main()
