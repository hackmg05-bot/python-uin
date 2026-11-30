"""Affichages de l'application de scolarité."""

from datetime import date

from scolarite.baremes import Decision
from scolarite.modeles import Etudiant, EtudiantBoursier
from scolarite.registre import Registre
from scolarite.statistiques import (
    statistiques_par_filiere,
    statistiques_par_module,
    tableau_des_notes,
)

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


def afficher_releve(etudiant: Etudiant) -> None:
    """Affiche le relevé de notes d'un étudiant."""
    print()
    print(f"Étudiant  : {etudiant.nom}")
    print(f"Matricule : {etudiant.matricule}")
    print(f"Filière   : {etudiant.filiere}")
    if isinstance(etudiant, EtudiantBoursier):
        print(f"Bourse    : {etudiant.bourse}")
    print("-" * LARGEUR)
    print(f"{'Module':<30}{'Coef.':>6}{'Note':>8}  Décision")
    for inscription in etudiant.inscriptions:
        module = inscription.module
        note = "-" if inscription.note is None else f"{inscription.note:.2f}"
        print(
            f"{module.nom:<30}{module.coefficient:>6}{note:>8}  {inscription.decision}"
        )
    print("-" * LARGEUR)

    moyenne = etudiant.moyenne_generale
    if moyenne is not None:
        print(f"{'Moyenne générale':<36}{moyenne:>8.2f}  {etudiant.mention}")
    print(f"{'Décision du jury':<36}{etudiant.decision:>8}")
    print(f"{'Frais de scolarité':<36}{etudiant.calculer_frais():>8} FCFA")


def afficher_classement(registre: Registre) -> None:
    """Affiche le classement général des étudiants notés."""
    print()
    print(f"{'Rang':<6}{'Nom':<24}{'Moyenne':>8}  {'Mention':<12}Décision")
    print("-" * LARGEUR)
    for rang, etudiant in enumerate(registre.classement(), start=1):
        moyenne = etudiant.moyenne_generale
        if moyenne is not None:
            print(
                f"{rang:<6}{etudiant.nom:<24}{moyenne:>8.2f}  "
                f"{etudiant.mention:<12}{etudiant.decision}"
            )


def afficher_filieres(registre: Registre) -> None:
    """Affiche les étudiants de chaque filière."""
    print()
    for filiere, etudiants in registre.par_filiere().items():
        print(f"{filiere} ({len(etudiants)})")
        for etudiant in etudiants:
            print(f"  {etudiant}")


def afficher_bilan(registre: Registre) -> None:
    """Affiche le nombre d'étudiants par décision et le total des frais attendus."""
    print()
    for decision in Decision:
        nombre = sum(
            1 for etudiant in registre.etudiants if etudiant.decision is decision
        )
        print(f"{decision:<12}: {nombre}")
    total = sum(etudiant.calculer_frais() for etudiant in registre.etudiants)
    print(f"Frais de scolarité attendus : {total} FCFA")


def afficher_controle(registre: Registre) -> None:
    """Signale les inscriptions pour lesquelles aucune note n'est enregistrée."""
    print()
    print(f"Étudiants : {len(registre)} - modules : {len(registre.modules)}")
    print("Inscriptions sans note :")
    for etudiant, inscription in registre.inscriptions_sans_note():
        print(f"  {etudiant.nom} - {inscription.module.nom}")


def afficher_statistiques(registre: Registre) -> None:
    """Affiche les statistiques par module et par filière."""
    notes = tableau_des_notes(registre)
    print()
    print("Statistiques par module")
    print("-" * LARGEUR)
    print(f"{'Module':<26}{'Notes':>6}{'Moy.':>7}{'Min.':>7}{'Max.':>7}{'Réussite':>9}")
    for module, ligne in statistiques_par_module(notes).iterrows():
        print(
            f"{module:<26}{ligne['notes']:>6.0f}{ligne['moyenne']:>7.2f}"
            f"{ligne['minimum']:>7.2f}{ligne['maximum']:>7.2f}{ligne['taux']:>7.0f} %"
        )
    print()
    print("Statistiques par filière")
    print("-" * LARGEUR)
    print(f"{'Filière':<26}{'Étudiants':>10}{'Moyenne':>9}{'Validés':>9}")
    for filiere, ligne in statistiques_par_filiere(notes).iterrows():
        print(
            f"{filiere:<26}{ligne['etudiants']:>10.0f}{ligne['moyenne']:>9.2f}{ligne['valides']:>9.0f}"
        )
