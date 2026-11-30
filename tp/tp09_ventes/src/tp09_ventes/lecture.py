"""Lecture du fichier des ventes."""

import csv
from pathlib import Path

type Vente = tuple[str, str, str, int, int]


def lire_ventes(chemin: Path) -> tuple[list[Vente], list[str]]:
    """Lit les ventes dans un fichier CSV (jour, client, article, quantite, prix).

    Renvoie les ventes valides et la liste des anomalies, avec leur numéro de ligne.
    Une ligne fautive est ignorée ; elle n'arrête pas la lecture.
    """
    ventes: list[Vente] = []
    anomalies: list[str] = []
    with chemin.open(encoding="utf-8", newline="") as fichier:
        lecteur = csv.DictReader(fichier, delimiter=";")
        for ligne in lecteur:
            numero = lecteur.line_num
            try:
                if None in ligne.values():
                    raise ValueError("ligne incomplète")
                quantite = int(ligne["quantite"])
                prix = int(ligne["prix"])
                if quantite <= 0 or prix <= 0:
                    raise ValueError("quantité ou prix négatif ou nul")
            except ValueError as erreur:
                anomalies.append(f"ligne {numero} : {erreur}")
                continue
            ventes.append(
                (ligne["jour"], ligne["client"], ligne["article"], quantite, prix)
            )
    return ventes, anomalies
