"""Le catalogue de la bibliothèque, conservé dans le schéma bibliotheque d'une base PostgreSQL."""

import psycopg

from tp13_bibliotheque.erreurs import (
    LivreDejaEmprunteError,
    LivreInconnuError,
    LivreNonEmprunteError,
)
from tp13_bibliotheque.modeles import Emprunt, Livre

SCHEMA = [
    "CREATE SCHEMA IF NOT EXISTS bibliotheque",
    """
    CREATE TABLE IF NOT EXISTS bibliotheque.livre (
        identifiant INTEGER GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
        titre TEXT NOT NULL,
        auteur TEXT NOT NULL
    )
    """,
    """
    CREATE TABLE IF NOT EXISTS bibliotheque.emprunt (
        identifiant_livre INTEGER NOT NULL REFERENCES bibliotheque.livre (identifiant),
        matricule VARCHAR(13) NOT NULL,
        date_emprunt DATE NOT NULL,
        date_retour DATE,
        PRIMARY KEY (identifiant_livre, date_emprunt),
        CHECK (date_retour IS NULL OR date_retour >= date_emprunt)
    )
    """,
    """
    CREATE UNIQUE INDEX IF NOT EXISTS un_seul_emprunt_en_cours
    ON bibliotheque.emprunt (identifiant_livre) WHERE date_retour IS NULL
    """,
]


class Catalogue:
    """Les livres et les emprunts, conservés dans une base PostgreSQL."""

    def __init__(self, connexion: psycopg.Connection) -> None:
        self.connexion = connexion

    def creer_tables(self) -> None:
        """Crée le schéma et les tables ; les clés étrangères sont toujours vérifiées."""
        with self.connexion.transaction():
            for instruction in SCHEMA:
                self.connexion.execute(instruction)

    def vider(self) -> None:
        """Supprime tous les emprunts et tous les livres."""
        with self.connexion.transaction():
            self.connexion.execute("DELETE FROM bibliotheque.emprunt")
            self.connexion.execute("DELETE FROM bibliotheque.livre")

    def ajouter_livre(self, titre: str, auteur: str) -> Livre:
        """Insère un livre et le renvoie, avec l'identifiant attribué par la base."""
        with self.connexion.transaction():
            ligne = self.connexion.execute(
                "INSERT INTO bibliotheque.livre (titre, auteur) VALUES (%s, %s) "
                "RETURNING identifiant",
                (titre, auteur),
            ).fetchone()
        assert ligne is not None
        return Livre(ligne[0], titre, auteur)

    def chercher_livres(self, texte: str) -> list[Livre]:
        """Renvoie les livres dont le titre ou l'auteur contient le texte."""
        motif = f"%{texte}%"
        lignes = self.connexion.execute(
            "SELECT identifiant, titre, auteur FROM bibliotheque.livre "
            "WHERE titre ILIKE %s OR auteur ILIKE %s ORDER BY titre",
            (motif, motif),
        ).fetchall()
        return [Livre(*ligne) for ligne in lignes]

    def emprunter(self, identifiant: int, matricule: str, jour: str) -> None:
        """Enregistre un emprunt.

        Lève LivreInconnuError si le livre n'existe pas, et LivreDejaEmprunteError
        s'il est déjà emprunté et non rendu. En cas de refus, rien n'est enregistré.
        """
        try:
            with self.connexion.transaction():
                livre = self.connexion.execute(
                    "SELECT identifiant FROM bibliotheque.livre WHERE identifiant = %s",
                    (identifiant,),
                ).fetchone()
                if livre is None:
                    raise LivreInconnuError(
                        f"Aucun livre ne porte l'identifiant {identifiant}."
                    )
                self.connexion.execute(
                    "INSERT INTO bibliotheque.emprunt "
                    "(identifiant_livre, matricule, date_emprunt) VALUES (%s, %s, %s)",
                    (identifiant, matricule, jour),
                )
        except psycopg.errors.UniqueViolation as erreur:
            raise LivreDejaEmprunteError(
                f"Le livre {identifiant} est déjà emprunté."
            ) from erreur

    def rendre(self, identifiant: int, jour: str) -> None:
        """Enregistre le retour d'un livre ; lève LivreNonEmprunteError s'il n'est pas sorti."""
        with self.connexion.transaction():
            curseur = self.connexion.execute(
                "UPDATE bibliotheque.emprunt SET date_retour = %s "
                "WHERE identifiant_livre = %s AND date_retour IS NULL",
                (jour, identifiant),
            )
            if curseur.rowcount == 0:
                raise LivreNonEmprunteError(
                    f"Le livre {identifiant} n'est pas emprunté."
                )

    def livres_empruntes(self) -> list[tuple[Livre, Emprunt]]:
        """Renvoie les livres en cours d'emprunt, avec leur emprunt."""
        lignes = self.connexion.execute(
            "SELECT l.identifiant, l.titre, l.auteur, e.matricule, e.date_emprunt "
            "FROM bibliotheque.livre l "
            "JOIN bibliotheque.emprunt e ON l.identifiant = e.identifiant_livre "
            "WHERE e.date_retour IS NULL ORDER BY l.titre"
        ).fetchall()
        return [
            (Livre(ident, titre, auteur), Emprunt(ident, matricule, str(date_emprunt)))
            for ident, titre, auteur, matricule, date_emprunt in lignes
        ]

    def compter_emprunts_par_auteur(self) -> dict[str, int]:
        """Renvoie, pour chaque auteur, le nombre total d'emprunts de ses livres."""
        lignes = self.connexion.execute(
            "SELECT l.auteur, COUNT(*) FROM bibliotheque.livre l "
            "JOIN bibliotheque.emprunt e ON l.identifiant = e.identifiant_livre "
            "GROUP BY l.auteur ORDER BY l.auteur"
        ).fetchall()
        return {auteur: nombre for auteur, nombre in lignes}
