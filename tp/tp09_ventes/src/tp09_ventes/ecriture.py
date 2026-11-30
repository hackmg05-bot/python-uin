"""Écriture des résultats dans des fichiers texte, JSON et CSV."""

import csv
import json
from datetime import date
from pathlib import Path


def ecrire_rapport(
    chemin: Path, chiffres: dict[str, int], anomalies: list[str]
) -> None:
    """Écrit le rapport texte : chiffre par article, total général et anomalies."""
    with chemin.open("w", encoding="utf-8") as fichier:
        fichier.write("Chiffre d'affaires par article\n")
        fichier.write("-" * 30 + "\n")
        for article, montant in sorted(
            chiffres.items(), key=lambda couple: couple[1], reverse=True
        ):
            fichier.write(f"{article:<15}{montant:>10} FCFA\n")
        fichier.write("-" * 30 + "\n")
        fichier.write(f"{'Total':<15}{sum(chiffres.values()):>10} FCFA\n")
        fichier.write("\nAnomalies\n")
        for anomalie in anomalies:
            fichier.write(f"  {anomalie}\n")


def ecrire_resume(
    chemin: Path,
    nombre_ventes: int,
    par_article: dict[str, int],
    par_client: dict[str, int],
    par_jour: dict[str, int],
) -> None:
    """Écrit le résumé au format JSON."""
    resume = {
        "date": date.today().isoformat(),
        "ventes_valides": nombre_ventes,
        "total": sum(par_article.values()),
        "par_article": par_article,
        "par_client": par_client,
        "par_jour": par_jour,
    }
    with chemin.open("w", encoding="utf-8") as fichier:
        json.dump(resume, fichier, ensure_ascii=False, indent=2)


def ecrire_chiffre_par_jour(chemin: Path, par_jour: dict[str, int]) -> None:
    """Écrit le chiffre d'affaires de chaque jour dans un fichier CSV."""
    with chemin.open("w", encoding="utf-8", newline="") as fichier:
        redacteur = csv.writer(fichier, delimiter=";")
        redacteur.writerow(["jour", "chiffre"])
        for jour, montant in par_jour.items():
            redacteur.writerow([jour, montant])
