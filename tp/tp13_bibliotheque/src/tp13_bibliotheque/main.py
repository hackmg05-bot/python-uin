"""Petit programme principal, identique pour les deux stockages."""

import os
import sqlite3
import sys

from tp13_bibliotheque.erreurs import BibliothequeError
from tp13_bibliotheque.stockage_sqlite import Catalogue as CatalogueSQLite

VARIABLE_ADRESSE = "BIBLIOTHEQUE_POSTGRES"


def demonstration(catalogue: CatalogueSQLite) -> None:
    """Ajoute trois livres, enregistre des emprunts et affiche les résultats."""
    catalogue.creer_tables()
    catalogue.vider()
    python = catalogue.ajouter_livre("Apprendre Python", "Swinnen")
    sql = catalogue.ajouter_livre("Bases de données relationnelles", "Gardarin")
    algo = catalogue.ajouter_livre("Algorithmique", "Cormen")

    catalogue.emprunter(python.identifiant, "UIN-2024-0137", "2026-11-02")
    catalogue.emprunter(sql.identifiant, "UIN-2024-0092", "2026-11-03")
    catalogue.rendre(sql.identifiant, "2026-11-10")
    catalogue.emprunter(sql.identifiant, "UIN-2024-0021", "2026-11-12")
    catalogue.emprunter(algo.identifiant, "UIN-2024-0158", "2026-11-14")
    try:
        catalogue.emprunter(python.identifiant, "UIN-2024-0075", "2026-11-15")
    except BibliothequeError as erreur:
        print(f"Refusé : {erreur}")

    print(
        "Recherche « base » :",
        [livre.titre for livre in catalogue.chercher_livres("base")],
    )
    print("Livres en cours d'emprunt :")
    for livre, emprunt in catalogue.livres_empruntes():
        print(
            f"  {livre.titre:<34}{emprunt.matricule}  depuis le {emprunt.date_emprunt}"
        )
    print("Emprunts par auteur :", catalogue.compter_emprunts_par_auteur())


def main() -> None:
    """Lance la démonstration sur SQLite (par défaut) ou sur PostgreSQL."""
    stockage = sys.argv[1] if len(sys.argv) > 1 else "sqlite"
    if stockage == "postgres":
        import psycopg

        from tp13_bibliotheque.stockage_postgres import Catalogue as CataloguePostgres

        adresse = os.environ.get(VARIABLE_ADRESSE)
        if adresse is None:
            print(f"Définissez la variable d'environnement {VARIABLE_ADRESSE}.")
            sys.exit(1)
        with psycopg.connect(adresse) as connexion:
            demonstration(CataloguePostgres(connexion))  # type: ignore[arg-type]
    else:
        connexion = sqlite3.connect(":memory:")
        demonstration(CatalogueSQLite(connexion))
        connexion.close()


if __name__ == "__main__":
    main()
