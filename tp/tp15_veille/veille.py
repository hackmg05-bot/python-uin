"""Veille de la salle informatique : range les dépôts, sauvegarde et rend compte."""

import argparse
import logging
import sys
from datetime import datetime
from pathlib import Path

from rangement import (
    lire_equipements,
    purger,
    ranger_depots,
    repond_au_ping,
    sauvegarder,
)

journal = logging.getLogger("veille")


def dossier(texte: str) -> Path:
    """Convertit une option en chemin, en refusant une valeur vide."""
    if not texte.strip():
        raise argparse.ArgumentTypeError("le nom de dossier ne peut pas être vide")
    return Path(texte)


def lire_options(arguments: list[str] | None = None) -> argparse.Namespace:
    """Lit les options de la ligne de commande."""
    analyseur = argparse.ArgumentParser(
        description="Veille de la salle informatique : rangement, sauvegarde, équipements."
    )
    analyseur.add_argument("--depots", type=dossier, default=Path("depots"))
    analyseur.add_argument("--classement", type=dossier, default=Path("classement"))
    analyseur.add_argument("--sauvegardes", type=dossier, default=Path("sauvegardes"))
    analyseur.add_argument("--garder", type=int, default=3, metavar="N")
    analyseur.add_argument(
        "--journal", type=dossier, default=Path("journaux/veille.log")
    )
    analyseur.add_argument("--equipements", type=dossier, metavar="FICHIER")
    analyseur.add_argument(
        "--simulation",
        action="store_true",
        help="montre ce qui serait fait sans rien déplacer",
    )
    return analyseur.parse_args(arguments)


def configurer_journal(chemin: Path) -> None:
    """Envoie le journal à la fois dans un fichier et à l'écran."""
    chemin.parent.mkdir(parents=True, exist_ok=True)
    logging.basicConfig(
        level=logging.INFO,
        format="%(asctime)s %(levelname)-8s %(message)s",
        datefmt="%Y-%m-%d %H:%M:%S",
        handlers=[
            logging.FileHandler(chemin, encoding="utf-8"),
            logging.StreamHandler(),
        ],
        force=True,
    )


def main(arguments: list[str] | None = None) -> int:
    """Lance la veille et renvoie le code de retour : 0 si tout va bien, 1 sinon."""
    options = lire_options(arguments)
    configurer_journal(options.journal)
    journal.info("Début de la veille%s", " (simulation)" if options.simulation else "")

    if not options.depots.is_dir():
        journal.error("Dossier des dépôts introuvable : %s", options.depots)
        return 1

    deplaces, refuses = ranger_depots(
        options.depots, options.classement, options.simulation
    )
    for nom in refuses:
        journal.warning("Fichier refusé (nom mal formé ou déjà rangé) : %s", nom)
    journal.info("%d fichier(s) rangé(s), %d refusé(s)", deplaces, len(refuses))

    if not options.simulation and options.classement.is_dir():
        archive = sauvegarder(options.classement, options.sauvegardes, datetime.now())
        journal.info("Sauvegarde écrite : %s", archive)
        for ancienne in purger(options.sauvegardes, options.garder):
            journal.info("Ancienne sauvegarde supprimée : %s", ancienne.name)

    if options.equipements is not None:
        for nom, adresse in lire_equipements(options.equipements):
            if repond_au_ping(adresse):
                journal.info("Équipement %s (%s) : répond", nom, adresse)
            else:
                journal.error("Équipement %s (%s) : ne répond pas", nom, adresse)

    journal.info("Fin de la veille")
    return 0


if __name__ == "__main__":
    sys.exit(main())
