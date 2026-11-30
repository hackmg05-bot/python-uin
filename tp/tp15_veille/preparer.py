"""Script d'essai : crée le dossier depots avec une douzaine de travaux déposés."""

from pathlib import Path

DEPOTS = Path("depots")
NOMS = [
    "UIN-2024-0137_tp1.zip",
    "UIN-2024-0137_tp2.zip",
    "UIN-2024-0137_tp3.zip",
    "UIN-2024-0092_tp1.zip",
    "UIN-2024-0092_tp2.zip",
    "UIN-2024-0021_tp1.zip",
    "UIN-2024-0021_tp3.zip",
    "UIN-2024-0158_tp2.zip",
    "UIN-2024-0075_tp1.zip",
    "UIN-2023-0210_tp3.zip",
    "devoir_salima.zip",
    "UIN-24-137_tp1.zip",
]


def main() -> None:
    """Crée le dossier des dépôts et y place les fichiers d'essai."""
    DEPOTS.mkdir(exist_ok=True)
    for nom in NOMS:
        (DEPOTS / nom).write_text(f"Contenu de {nom}\n", encoding="utf-8")
    print(f"{len(NOMS)} fichiers créés dans {DEPOTS}")


if __name__ == "__main__":
    main()
