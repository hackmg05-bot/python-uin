"""Fabrique le fichier mesures.csv du travail pratique noté du chapitre 14."""

import csv
import random
from datetime import datetime, timedelta
from pathlib import Path

OPERATEURS = {"SahelTel": 9.0, "NigerNet": 6.5, "Kaoura Mobile": 4.5}
QUARTIERS = {
    "Plateau": 1.2,
    "Yantala": 1.0,
    "Lazaret": 0.9,
    "Harobanda": 0.7,
    "Talladjé": 0.8,
}
DEBUT = datetime(2026, 11, 2, 6, 0)
NOMBRE_DE_MESURES = 600

random.seed(1447)

lignes: list[list[str]] = []
for _ in range(NOMBRE_DE_MESURES):
    instant = DEBUT + timedelta(days=random.randrange(7), hours=random.randrange(18))
    operateur = random.choice(list(OPERATEURS))
    quartier = random.choice(list(QUARTIERS))
    charge = 0.55 if 19 <= instant.hour <= 22 else 1.0
    base = OPERATEURS[operateur] * QUARTIERS[quartier] * charge
    debit = round(random.triangular(0.3 * base, 1.7 * base, base), 2)
    latence = round(random.triangular(25, 180, 400 / (debit + 4)))
    lignes.append(
        [
            instant.isoformat(sep=" ", timespec="minutes"),
            quartier,
            operateur,
            str(debit),
            str(latence),
        ]
    )

for numero in random.sample(range(NOMBRE_DE_MESURES), 12):
    lignes[numero][3] = ""
for numero in random.sample(range(NOMBRE_DE_MESURES), 8):
    lignes[numero][4] = ""
lignes.extend(random.sample(lignes, 6))

with Path("mesures.csv").open("w", encoding="utf-8", newline="") as fichier:
    ecrivain = csv.writer(fichier, delimiter=";")
    ecrivain.writerow(["instant", "quartier", "operateur", "debit", "latence"])
    ecrivain.writerows(lignes)

print(f"{len(lignes)} lignes écrites dans mesures.csv")
