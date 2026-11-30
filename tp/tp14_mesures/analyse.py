"""Analyse des mesures de qualité de l'internet mobile à Niamey (2 au 8 novembre 2026)."""

from pathlib import Path

import matplotlib.pyplot as plt
import pandas as pd

FICHIER = Path("mesures.csv")
SEUIL_DEGRADE = 2


def charger(chemin: Path) -> pd.DataFrame:
    """Charge les mesures, la colonne instant étant convertie en date."""
    return pd.read_csv(chemin, sep=";", parse_dates=["instant"])


def nettoyer(mesures: pd.DataFrame) -> pd.DataFrame:
    """Supprime les lignes en double et les lignes sans débit."""
    # Les lignes sans latence sont conservées : leur débit reste une mesure valide,
    # utile pour toutes les questions sur le débit. Les fonctions sur la latence
    # ignorent d'elles-mêmes les valeurs manquantes.
    return mesures.drop_duplicates().dropna(subset=["debit"])


def debit_par_operateur(mesures: pd.DataFrame) -> pd.DataFrame:
    """Débit moyen et médian de chaque opérateur, du meilleur au moins bon."""
    resultat = mesures.groupby("operateur")["debit"].agg(["mean", "median"])
    return resultat.sort_values("mean", ascending=False)


def latence_mediane_par_quartier(mesures: pd.DataFrame) -> pd.Series:
    """Latence médiane de chaque quartier."""
    return mesures.groupby("quartier")["latence"].median().sort_values()


def tableau_croise(mesures: pd.DataFrame) -> pd.DataFrame:
    """Débit moyen avec les quartiers en lignes et les opérateurs en colonnes."""
    return mesures.pivot_table(
        index="quartier", columns="operateur", values="debit", aggfunc="mean"
    )


def quartier_plus_grand_ecart(croise: pd.DataFrame) -> str:
    """Quartier où l'écart entre le meilleur et le moins bon opérateur est le plus grand."""
    ecarts = croise.max(axis=1) - croise.min(axis=1)
    return str(ecarts.idxmax())


def pourcentage_degrade(mesures: pd.DataFrame) -> pd.Series:
    """Pourcentage de mesures dégradées (débit inférieur à 2 Mbit/s) par opérateur."""
    degrade = mesures["debit"] < SEUIL_DEGRADE
    return (degrade.groupby(mesures["operateur"]).mean() * 100).round(1)


def debit_par_heure(mesures: pd.DataFrame) -> pd.Series:
    """Débit moyen selon l'heure de la journée, tous opérateurs confondus."""
    return mesures.groupby(mesures["instant"].dt.hour)["debit"].mean()


def heures_chargees(par_heure: pd.Series, nombre: int = 4) -> list[int]:
    """Les heures où le débit moyen est le plus faible, dans l'ordre chronologique."""
    return sorted(int(heure) for heure in par_heure.nsmallest(nombre).index)


def tracer_debit_par_operateur(par_operateur: pd.DataFrame, chemin: Path) -> None:
    """Diagramme en barres du débit moyen par opérateur."""
    figure, axe = plt.subplots(figsize=(7, 4.5))
    axe.bar(par_operateur.index, par_operateur["mean"], color="#3B6EA8")
    axe.set_title("Débit moyen par opérateur (Niamey, 2-8 novembre 2026)")
    axe.set_xlabel("Opérateur")
    axe.set_ylabel("Débit moyen (Mbit/s)")
    figure.tight_layout()
    figure.savefig(chemin, dpi=120)
    plt.close(figure)


def tracer_debit_par_heure(mesures: pd.DataFrame, chemin: Path) -> None:
    """Courbes du débit moyen selon l'heure, une courbe par opérateur."""
    croise = mesures.pivot_table(
        index=mesures["instant"].dt.hour,
        columns="operateur",
        values="debit",
        aggfunc="mean",
    )
    figure, axe = plt.subplots(figsize=(8, 4.5))
    for operateur in croise.columns:
        axe.plot(croise.index, croise[operateur], marker="o", label=operateur)
    axe.set_xticks(list(croise.index))
    axe.set_title("Débit moyen selon l'heure de la journée")
    axe.set_xlabel("Heure (h)")
    axe.set_ylabel("Débit moyen (Mbit/s)")
    axe.legend(title="Opérateur")
    axe.grid(alpha=0.3)
    figure.tight_layout()
    figure.savefig(chemin, dpi=120)
    plt.close(figure)


def main() -> None:
    """Affiche les réponses dans l'ordre des questions et enregistre les graphiques."""
    mesures = charger(FICHIER)
    print("1. Dimensions :", mesures.shape)
    print(mesures.dtypes.to_string())
    print()
    print("2. Valeurs manquantes par colonne :")
    print(mesures.isna().sum().to_string())
    print("   Lignes en double :", mesures.duplicated().sum())
    print()
    propres = nettoyer(mesures)
    print("3. Lignes restantes après nettoyage :", len(propres))
    print()
    par_operateur = debit_par_operateur(propres)
    print("4. Débit moyen et médian par opérateur (Mbit/s) :")
    print(par_operateur.round(2).to_string())
    print()
    print("5. Latence médiane par quartier (ms) :")
    print(latence_mediane_par_quartier(propres).to_string())
    print()
    croise = tableau_croise(propres)
    print("6. Débit moyen par quartier et par opérateur (Mbit/s) :")
    print(croise.round(2).to_string())
    print("   Plus grand écart entre opérateurs :", quartier_plus_grand_ecart(croise))
    print()
    print("7. Mesures dégradées (débit < 2 Mbit/s), en % :")
    print(pourcentage_degrade(propres).to_string())
    print()
    par_heure = debit_par_heure(propres)
    print("8. Débit moyen selon l'heure (Mbit/s) :")
    print(par_heure.round(2).to_string())
    heures = ", ".join(f"{heure} h" for heure in heures_chargees(par_heure))
    print(
        f"   Le réseau est le plus chargé le soir, à {heures} : le débit y est le plus faible."
    )

    tracer_debit_par_operateur(par_operateur, Path("debit_par_operateur.png"))
    tracer_debit_par_heure(propres, Path("debit_par_heure.png"))
    print()
    print("Graphiques écrits : debit_par_operateur.png, debit_par_heure.png")


if __name__ == "__main__":
    main()
