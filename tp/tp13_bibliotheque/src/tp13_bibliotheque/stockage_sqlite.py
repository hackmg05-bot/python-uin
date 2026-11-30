"""Le catalogue de la bibliothèque, conservé dans une base SQLite."""

import sqlite3

from tp13_bibliotheque.erreurs import (
    LivreDejaEmprunteError,
    LivreInconnuError,
    LivreNonEmprunteError,
)
from tp13_bibliotheque.modeles import Emprunt, Livre

SCHEMA = [
    """
    CREATE TABLE IF NOT EXISTS livre (
        identifiant INTEGER PRIMARY KEY,
        titre TEXT NOT NULL,
        auteur TEXT NOT NULL
    )
    """,
    """
    CREATE TABLE IF NOT EXISTS emprunt (
        identifiant_livre INTEGER NOT NULL REFERENCES livre (identifiant),
        matricule TEXT NOT NULL,
        date_emprunt TEXT NOT NULL,
        date_retour TEXT,
        PRIMARY KEY (identifiant_livre, date_emprunt),
        CHECK (date_retour IS NULL OR date_retour >= date_emprunt)
    )
    """,
    """
    CREATE UNIQUE INDEX IF NOT EXISTS un_seul_emprunt_en_cours
    ON emprunt (identifiant_livre) WHERE date_retour IS NULL
    """,
]


class Catalogue:
    """Les livres et les emprunts, conservés dans une base SQLite."""

    def __init__(self, connexion: sqlite3.Connection) -> None:
        self.connexion = connexion

    def creer_tables(self) -> None:
        """Crée les tables et active la vérification des clés étrangères."""
        self.connexion.execute("PRAGMA foreign_keys = ON")
        with self.connexion:
            for instruction in SCHEMA:
                self.connexion.execute(instruction)

    def vider(self) -> None:
        """Supprime tous les emprunts et tous les livres."""
        with self.connexion:
            self.connexion.execute("DELETE FROM emprunt")
            self.connexion.execute("DELETE FROM livre")

    def ajouter_livre(self, titre: str, auteur: str) -> Livre:
        """Insère un livre et le renvoie, avec l'identifiant attribué par la base."""
        with self.connexion:
            curseur = self.connexion.execute(
                "INSERT INTO livre (titre, auteur) VALUES (?, ?)", (titre, auteur)
            )
        identifiant = curseur.lastrowid
        assert identifiant is not None
        return Livre(identifiant, titre, auteur)

    def chercher_livres(self, texte: str) -> list[Livre]:
        """Renvoie les livres dont le titre ou l'auteur contient le texte."""
        motif = f"%{texte}%"
        lignes = self.connexion.execute(
            "SELECT identifiant, titre, auteur FROM livre "
            "WHERE titre LIKE ? OR auteur LIKE ? ORDER BY titre",
            (motif, motif),
        ).fetchall()
        return [Livre(*ligne) for ligne in lignes]

    def emprunter(self, identifiant: int, matricule: str, jour: str) -> None:
        """Enregistre un emprunt.

        Lève LivreInconnuError si le livre n'existe pas, et LivreDejaEmprunteError
        s'il est déjà emprunté et non rendu. En cas de refus, rien n'est enregistré.
        """
        with self.connexion:
            livre = self.connexion.execute(
                "SELECT identifiant FROM livre WHERE identifiant = ?", (identifiant,)
            ).fetchone()
            if livre is None:
                raise LivreInconnuError(
                    f"Aucun livre ne porte l'identifiant {identifiant}."
                )
            try:
                self.connexion.execute(
                    "INSERT INTO emprunt (identifiant_livre, matricule, date_emprunt) "
                    "VALUES (?, ?, ?)",
                    (identifiant, matricule, jour),
                )
            except sqlite3.IntegrityError as erreur:
                raise LivreDejaEmprunteError(
                    f"Le livre {identifiant} est déjà emprunté."
                ) from erreur

    def rendre(self, identifiant: int, jour: str) -> None:
        """Enregistre le retour d'un livre ; lève LivreNonEmprunteError s'il n'est pas sorti."""
        with self.connexion:
            curseur = self.connexion.execute(
                "UPDATE emprunt SET date_retour = ? "
                "WHERE identifiant_livre = ? AND date_retour IS NULL",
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
            "FROM livre l JOIN emprunt e ON l.identifiant = e.identifiant_livre "
            "WHERE e.date_retour IS NULL ORDER BY l.titre"
        ).fetchall()
        return [
            (Livre(ident, titre, auteur), Emprunt(ident, matricule, date_emprunt))
            for ident, titre, auteur, matricule, date_emprunt in lignes
        ]

    def compter_emprunts_par_auteur(self) -> dict[str, int]:
        """Renvoie, pour chaque auteur, le nombre total d'emprunts de ses livres."""
        lignes = self.connexion.execute(
            "SELECT l.auteur, COUNT(*) FROM livre l "
            "JOIN emprunt e ON l.identifiant = e.identifiant_livre "
            "GROUP BY l.auteur ORDER BY l.auteur"
        ).fetchall()
        return {auteur: nombre for auteur, nombre in lignes}
