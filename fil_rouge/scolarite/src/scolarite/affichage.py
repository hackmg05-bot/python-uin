"""Affichages de l'application de scolarité."""

from datetime import date

from scolarite.calculs import (
    calculer_moyenne_generale,
    classer,
    determiner_decision,
    determiner_mention,
    regrouper_par_filiere,
    trouver_doublons,
    trouver_notes_manquantes,
)
from scolarite.donnees import COEFFICIENTS, Fiches, Inscription, Notes
from scolarite.registre import chercher_etudiant

UNIVERSITE = "Université Islamique du Niger"
ANNEE = "2026-2027"
LARGEUR = 62


def afficher_entete() -> None:
    """Affiche le bandeau d'accueil de l'application."""
    print("=" * LARGEUR)
    print("Gestion des inscriptions et des résultats")
    print(UNIVERSITE)
    print(f"Année universitaire {ANNEE} - édité le {date.today():%d/%m/%Y}")
    print("=" * LARGEUR)


def afficher_releve(matricule: str, etudiants: Fiches, notes: Notes) -> None:
    """Affiche le relevé de notes de l'étudiant portant ce matricule."""
    fiche = chercher_etudiant(etudiants, matricule)
    notes_etudiant = notes.get(matricule, {})

    print()
    print(f"Étudiant  : {fiche['nom']}")
    print(f"Matricule : {matricule}")
    print(f"Filière   : {fiche['filiere']}")
    print("-" * LARGEUR)
    print(f"{'Module':<30}{'Coef.':>6}{'Note':>8}  Décision")
    for module, coefficient in COEFFICIENTS.items():
        if module in notes_etudiant:
            note = notes_etudiant[module]
            print(
                f"{module:<30}{coefficient:>6}{note:>8.2f}  {determiner_decision(note)}"
            )
        else:
            print(f"{module:<30}{coefficient:>6}{'-':>8}  Non noté")
    print("-" * LARGEUR)

    if notes_etudiant:
        moyenne = calculer_moyenne_generale(notes_etudiant)
        print(f"{'Moyenne générale':<36}{moyenne:>8.2f}  {determiner_mention(moyenne)}")


def afficher_classement(etudiants: Fiches, notes: Notes) -> None:
    """Affiche le classement général de la promotion."""
    print()
    print(f"{'Rang':<6}{'Nom':<24}{'Moyenne':>8}  {'Mention':<12}Décision")
    print("-" * LARGEUR)
    for rang, (matricule, moyenne) in enumerate(classer(notes), start=1):
        nom = etudiants[matricule]["nom"]
        mention = determiner_mention(moyenne)
        print(
            f"{rang:<6}{nom:<24}{moyenne:>8.2f}  {mention:<12}{determiner_decision(moyenne)}"
        )


def afficher_filieres(etudiants: Fiches) -> None:
    """Affiche les étudiants de chaque filière."""
    print()
    for filiere, noms in regrouper_par_filiere(etudiants).items():
        print(f"{filiere} ({len(noms)})")
        for nom in noms:
            print(f"  {nom}")


def afficher_controle(
    inscriptions: list[Inscription], etudiants: Fiches, notes: Notes
) -> None:
    """Signale les inscriptions en double et celles qui n'ont pas de note."""
    print()
    print(f"Inscriptions saisies    : {len(inscriptions)}")
    print(f"Inscriptions distinctes : {len(set(inscriptions))}")

    print("Inscriptions en double :")
    for matricule, module in sorted(trouver_doublons(inscriptions)):
        print(f"  {etudiants[matricule]['nom']} - {module}")

    print("Inscriptions sans note :")
    for matricule, module in sorted(trouver_notes_manquantes(inscriptions, notes)):
        print(f"  {etudiants[matricule]['nom']} - {module}")
