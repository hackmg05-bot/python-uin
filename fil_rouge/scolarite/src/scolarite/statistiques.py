"""Statistiques et graphiques sur les résultats, avec pandas et Matplotlib."""

from pathlib import Path

import matplotlib.pyplot as plt
import pandas as pd

from scolarite.registre import Registre

SEUIL_VALIDATION = 10
COLONNES = ["matricule", "nom", "filiere", "module", "coefficient", "note"]


def tableau_des_notes(registre: Registre) -> pd.DataFrame:
    """Renvoie un tableau d'une ligne par inscription ; une note absente vaut NaN."""
    lignes = [
        {
            "matricule": etudiant.matricule,
            "nom": etudiant.nom,
            "filiere": etudiant.filiere,
            "module": inscription.module.nom,
            "coefficient": inscription.module.coefficient,
            "note": inscription.note,
        }
        for etudiant in registre.etudiants
        for inscription in etudiant.inscriptions
    ]
    return pd.DataFrame(lignes, columns=COLONNES).astype({"note": "float64"})


def statistiques_par_module(notes: pd.DataFrame) -> pd.DataFrame:
    """Renvoie, pour chaque module, les effectifs, la moyenne, les extrêmes et la réussite."""
    avec_reussite = notes.assign(reussi=notes["note"] >= SEUIL_VALIDATION)
    statistiques = avec_reussite.groupby("module").agg(
        inscrits=("matricule", "count"),
        notes=("note", "count"),
        moyenne=("note", "mean"),
        minimum=("note", "min"),
        maximum=("note", "max"),
        reussites=("reussi", "sum"),
    )
    statistiques["taux"] = statistiques["reussites"] / statistiques["notes"] * 100
    return statistiques.round(2)


def moyennes_generales(notes: pd.DataFrame) -> pd.DataFrame:
    """Renvoie la moyenne pondérée de chaque étudiant ayant au moins une note."""
    evaluees = notes.dropna(subset=["note"]).copy()
    evaluees["points"] = evaluees["note"] * evaluees["coefficient"]
    totaux = evaluees.groupby(["matricule", "nom", "filiere"], as_index=False)[
        ["points", "coefficient"]
    ].sum()
    totaux["moyenne"] = totaux["points"] / totaux["coefficient"]
    return totaux[["matricule", "nom", "filiere", "moyenne"]]


def statistiques_par_filiere(notes: pd.DataFrame) -> pd.DataFrame:
    """Renvoie, pour chaque filière, l'effectif, la moyenne et le nombre de validations."""
    moyennes = moyennes_generales(notes)
    moyennes["valide"] = moyennes["moyenne"] >= SEUIL_VALIDATION
    statistiques = moyennes.groupby("filiere").agg(
        etudiants=("matricule", "count"),
        moyenne=("moyenne", "mean"),
        valides=("valide", "sum"),
    )
    return statistiques.round(2)


def tracer_moyennes_par_module(notes: pd.DataFrame, chemin: Path) -> None:
    """Enregistre le diagramme des moyennes par module."""
    moyennes = notes.groupby("module")["note"].mean().sort_values()
    figure, axes = plt.subplots(figsize=(8, 4.5))
    axes.barh(moyennes.index, moyennes.to_numpy(), color="#2f6f8f")
    axes.axvline(
        SEUIL_VALIDATION, color="#b03a2e", linestyle="--", label="Seuil de validation"
    )
    axes.set_xlim(0, 20)
    axes.set_xlabel("Moyenne sur 20")
    axes.set_title("Moyenne par module")
    axes.legend()
    figure.tight_layout()
    figure.savefig(chemin, dpi=150)
    plt.close(figure)


def tracer_modules_par_filiere(notes: pd.DataFrame, chemin: Path) -> None:
    """Enregistre le diagramme des moyennes par module, une série par filière."""
    croise = notes.pivot_table(
        index="module", columns="filiere", values="note", aggfunc="mean"
    )
    figure, axes = plt.subplots(figsize=(8, 4.5))
    croise.plot.bar(ax=axes, rot=0, color=["#2f6f8f", "#d9a441"])
    axes.axhline(SEUIL_VALIDATION, color="#b03a2e", linestyle="--")
    axes.set_ylim(0, 20)
    axes.set_xlabel("")
    axes.set_ylabel("Moyenne sur 20")
    axes.set_title("Moyenne par module et par filière")
    axes.legend(title="Filière")
    figure.tight_layout()
    figure.savefig(chemin, dpi=150)
    plt.close(figure)


def produire_rapport(registre: Registre, dossier: Path) -> list[Path]:
    """Écrit les tableaux et les graphiques du rapport, et renvoie leurs chemins.
    Tant qu'aucune note n'est enregistrée, seuls les tableaux sont écrits :
    il n'y a rien à tracer.
    """
    dossier.mkdir(parents=True, exist_ok=True)
    notes = tableau_des_notes(registre)
    tableaux = [
        dossier / "statistiques_modules.csv",
        dossier / "statistiques_filieres.csv",
    ]
    statistiques_par_module(notes).to_csv(tableaux[0], sep=";", encoding="utf-8")
    statistiques_par_filiere(notes).to_csv(tableaux[1], sep=";", encoding="utf-8")
    if notes["note"].isna().all():
        return tableaux

    graphiques = [
        dossier / "moyennes_par_module.png",
        dossier / "modules_par_filiere.png",
    ]
    tracer_moyennes_par_module(notes, graphiques[0])
    tracer_modules_par_filiere(notes, graphiques[1])
    return tableaux + graphiques
