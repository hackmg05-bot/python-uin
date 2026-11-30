# TP 13 — La bibliothèque : SQLite et PostgreSQL

- Démonstration SQLite : `uv run bibliotheque`
- Tests : `uv run pytest`
- Démonstration PostgreSQL : définir la variable `BIBLIOTHEQUE_POSTGRES` (par exemple sous cmd : `set BIBLIOTHEQUE_POSTGRES=postgresql://utilisateur@localhost/uin_python`), puis `uv run bibliotheque postgres`.

PostgreSQL n'est pas installé sur ma machine : le module `stockage_postgres` est écrit, mais il n'a pas pu être lancé sur un serveur.

## Question 9 — Les modifications pour passer de SQLite à PostgreSQL

1. Import de `psycopg` à la place de `sqlite3`, et connexion avec `psycopg.connect(adresse)`. L'adresse est lue dans la variable d'environnement `BIBLIOTHEQUE_POSTGRES`.
2. Les paramètres des requêtes s'écrivent `%s` au lieu de `?`.
3. Les tables sont dans le schéma `bibliotheque` (`CREATE SCHEMA IF NOT EXISTS bibliotheque`, puis `bibliotheque.livre` et `bibliotheque.emprunt`).
4. La clé primaire automatique : `INTEGER GENERATED ALWAYS AS IDENTITY` au lieu de `INTEGER PRIMARY KEY`.
5. L'identifiant du livre ajouté est récupéré avec `RETURNING identifiant`, car `lastrowid` n'est pas disponible.
6. Les dates sont de vrais types `DATE`, et le matricule un `VARCHAR(13)`.
7. Plus besoin de `PRAGMA foreign_keys = ON` : PostgreSQL vérifie toujours les clés étrangères.
8. Les transactions s'écrivent `with connexion.transaction():` au lieu de `with connexion:`.
9. L'erreur de doublon est `psycopg.errors.UniqueViolation` au lieu de `sqlite3.IntegrityError`.
10. La recherche sans tenir compte des majuscules utilise `ILIKE` (en SQLite, `LIKE` l'ignore déjà pour les lettres sans accent).

## Question 11 — Comment empêcher un double emprunt ?

Par **une contrainte de la base** : l'index unique `un_seul_emprunt_en_cours` sur `identifiant_livre`, limité aux lignes `WHERE date_retour IS NULL`. Le code Python traduit l'erreur de la base (`IntegrityError` / `UniqueViolation`) en `LivreDejaEmprunteError`. L'existence du livre est, elle, vérifiée en Python (et par la clé étrangère).

Si deux bibliothécaires enregistraient le même emprunt au même instant :

- avec **seulement un test en Python** (« ce livre est-il déjà sorti ? » puis `INSERT`), les deux pourraient faire le test en même temps, voir tous les deux « libre », puis insérer tous les deux : le livre serait emprunté deux fois ;
- avec **la contrainte de la base**, la base refuse le second `INSERT`, quel que soit le moment : un seul emprunt réussit, l'autre reçoit l'erreur. C'est pour cela que la règle est dans la base.

## Question 12 — Où se trouve le mot de passe de la base ?

Nulle part dans le projet. L'adresse de connexion, avec le mot de passe, est lue dans la variable d'environnement `BIBLIOTHEQUE_POSTGRES`, définie dans le terminal (ou dans le fichier `pgpass` de PostgreSQL). Vérification : `git grep -i password` et `git grep -i mot_de_passe` ne trouvent rien dans les fichiers du dépôt.
