# Programmation Python — UIN 2026-2027

Travaux du cours de Programmation Python (M. M. S. Boureima), chapitres 1 à 15.

## Structure du dépôt

```
fil_rouge/
    scolarite_partie1/  application de scolarité, étapes 1 à 6 (un seul fichier main.py)
    scolarite/          application de scolarité en paquet, étapes 7 à 15
tp/
    tp01_prise_en_main/        tp09_ventes/
    tp02_ticket/               tp10_compte/
    tp03_caisse/               tp11_restaurant/
    tp04_caisse_fonctions/     tp12_panier/
    tp05_stock/                tp13_bibliotheque/
    tp06_ventes/               tp14_mesures/
    tp07_groupes/              tp15_veille/
    tp08_compte/
README.md
```

## Lancer un programme

```
cd tp/tp01_prise_en_main
uv run main.py
```

ou, sans uv : `python main.py`


## Fil rouge

- Étapes 1 à 6 : `fil_rouge/scolarite_partie1/main.py`, remplacé à chaque étape.
- Étapes 7 à 15 : le projet empaqueté `fil_rouge/scolarite` (`uv run scolarite`, `uv run pytest`).

L'historique Git montre les quinze étapes, une par commit.

# Réponses aux questions des TP

## TP 1 — Prise en main

### Question 2 — Résultat des commandes uv

`uv --version` :

```
uv 0.13.10 (e3e7c1eac 2026-11-24 x86_64-pc-windows-msvc)
```

`uv python list --only-installed` :

```
cpython-3.15.2-windows-x86_64-none    C:\Users\Maïsha\AppData\Local\Programs\Python\Python315\python.exe
```

### Question 4 — 2 puissance 64 dans un unsigned long de 64 bits ?

Non. `2 ** 64` vaut 18446744073709551616. Un `unsigned long` de 64 bits va de 0 à 2^64 − 1, soit 18446744073709551615 au maximum. 2^64 dépasse donc d'une unité. En Python, les entiers n'ont pas de limite de taille, c'est pourquoi le calcul fonctionne.

### Question 5 — Guillemet fermant oublié

`print("As-Salamou Aleykoum !)` provoque une **SyntaxError** :

```
SyntaxError: unterminated string literal (detected at line 1)
```

La chaîne de caractères n'est jamais fermée.

### Question 10 — Provoquer des erreurs dans main.py

| Erreur provoquée | Dernière ligne du message | Ligne indiquée |
|---|---|---|
| Suppression du `:` après `if moyenne >= 10` | `SyntaxError: expected ':'` | 11 |
| Ajout d'espaces devant `print("Module :", module)` | `IndentationError: unexpected indent` | 8 |
| `moyene` au lieu de `moyenne` dans le `print` | `NameError: name 'moyene' is not defined. Did you mean: 'moyenne'?` | 9 |

Après chaque essai, l'erreur a été corrigée.

## TP 2 — Ticket de caisse

### Question 5 — On saisit 850,5 pour le prix

Dernière ligne du message :

```
ValueError: invalid literal for int() with base 10: '850,5'
```

`int()` ne sait convertir qu'un texte qui représente un nombre entier. `850,5` contient une virgule (et en Python le séparateur décimal est le point) : la conversion échoue et le programme s'arrête.

### Question 6 — On retire `int(…)` autour de la quantité et on saisit 6

Oui, le programme s'arrête, mais pas tout de suite. La quantité reste la chaîne `"6"`.

- Ligne du montant brut : `prix_unitaire * quantite` fait `850 * "6"`. Multiplier une chaîne par un entier est permis : cela répète la chaîne 850 fois. Pas d'erreur ici.
- Ligne de la remise : `montant_brut * TAUX_REMISE` multiplie cette chaîne par `0.05`. C'est interdit, d'où :

```
TypeError: can't multiply sequence by non-int of type 'float'
```

La conversion `int(…)` a ensuite été remise.

## TP 3 — Caisse à plusieurs articles

### Question 7 — while ou for pour la saisie des articles ?

`while`, car on ne connaît pas à l'avance le nombre d'articles : la saisie s'arrête seulement quand l'utilisateur valide un nom vide.

### Question 8 — Nom vide dès le premier article

Sans précaution, le programme afficherait un récapitulatif vide (0 article, 0 FCFA) et demanderait quand même le mode de paiement, ce qui n'a pas de sens. Le programme a été corrigé : s'il n'y a aucun article, il affiche `Aucun article saisi : pas de ticket.` et s'arrête.

## TP 4 — Caisse réorganisée en fonctions

### Question 11 — Essai de calculer_remise dans le mode interactif

```
$ uv run python
>>> from main import calculer_remise
>>> calculer_remise(15000)
0
>>> calculer_remise(30000)
1500
>>> calculer_remise(60000)
6000
```

Les résultats sont ceux attendus : pas de remise sous 20 000 FCFA, 5 % entre 20 000 et 50 000 FCFA, 10 % au-dessus.

Cet essai était impossible avec le TP 3 : tout le code était écrit directement dans le fichier, sans fonction. Il n'y avait donc rien à importer, et l'import aurait lancé tout le programme (avec ses `input`). Ici, grâce à `if __name__ == "__main__":`, l'import ne lance pas `main()`.

## TP 5 — Suivi du stock

### Question 8 — Comment mettre à jour la quantité, puisqu'un tuple ne se modifie pas ?

On ne modifie pas le tuple : on en fabrique un nouveau, avec la nouvelle quantité, et on le met à la place de l'ancien dans la liste :

```python
stock[position] = (nom_article, prix_unitaire, quantite_en_stock - quantite)
```

La liste, elle, est modifiable.

### Question 10 — sort ou sorted dans trier_par_valeur ?

`sorted`. Il renvoie une **nouvelle** liste triée et laisse le stock dans son ordre d'origine, comme le demande l'énoncé. Avec `sort`, la liste `stock` aurait été triée sur place (l'ordre d'origine serait perdu), et `sort` renvoie `None` : la fonction n'aurait rien renvoyé d'utile.

### Question 11 — vendre modifie-t-elle la liste reçue ?

Oui : elle remplace l'article vendu dans la liste reçue. Sa docstring le précise : « La liste reçue est modifiée. »

## TP 6 — Analyse des ventes (TP noté)

À rendre : le fichier `main.py`. Pas de question à rédiger pour ce TP.

## TP 7 — Groupes du projet intégrateur

Lancement : `uv run groupes` (groupes de 3) ou `uv run groupes 4`.

### Question 8 — Les groupes changent-ils ? Et avec `random.seed` ?

Oui : à chaque lancement, `random.sample` mélange les noms différemment, donc les groupes changent.
Avec un appel à `random.seed(2026)` au début de `main`, le mélange devient identique à chaque lancement.

- On fixe la graine pour **reproduire** un résultat : un test, un débogage, ou pour pouvoir montrer comment un tirage a été obtenu.
- On ne la fixe **surtout pas** pour le vrai tirage au sort des groupes : il deviendrait prévisible, et donc plus vraiment au hasard.

### Question 9 — Pourquoi `jours_restants` reçoit-elle la date du jour en paramètre ?

Pour que la fonction donne toujours le même résultat avec les mêmes arguments. On peut ainsi la tester avec une date fixe (par exemple `jours_restants(date(2026, 12, 21), date(2026, 12, 7))` doit valoir 14), alors qu'un appel à `date.today()` à l'intérieur changerait le résultat chaque jour. La fonction reste un calcul pur : c'est `main` qui lit la date du jour.

## TP 8 — Compte de paiement mobile

Lancement : `uv run compte`.

### Question 8 — Qui lève l'exception, et qui la capture ?

| Essai | Exception | Levée par | Capturée par |
|---|---|---|---|
| Montant en lettres (`mille`) | `ValueError` | `int()`, dans `saisir_montant` | `saisir_montant`, qui redemande |
| Montant négatif (`-500`) | `MontantInvalideError` | `verifier_montant`, appelée par `deposer` ou `retirer` | `main` (`except CompteError`) |
| Retrait supérieur au solde | `SoldeInsuffisantError` | `retirer` | `main` (`except CompteError`) |
| Numéro de sept chiffres | `NumeroInvalideError` | `transferer` | `main` (`except CompteError`) |
| Ctrl+C | `KeyboardInterrupt` | Python, pendant un `input` | `main` (`except KeyboardInterrupt`), qui affiche l'historique et termine proprement |

### Question 9 — `except Exception` à la place de `except CompteError`

Avec une faute de frappe dans `retirer` (par exemple `montnt` au lieu de `montant`), Python lève une `NameError`.

- **Avec `except Exception`** : l'utilisateur voit seulement « Opération refusée : name 'montnt' is not defined » et le menu revient. On ne voit ni le fichier ni la ligne : le bug est caché et le programme continue comme si de rien n'était.
- **Avec `except CompteError`** (avant) : la `NameError` n'est pas capturée. Le programme s'arrête avec la trace complète, qui indique le fichier et la ligne de la faute.

Conclusion : on ne capture que les erreurs que l'on sait traiter (celles de l'application). Une faute de programmation doit arrêter le programme pour être vue et corrigée.

## TP 9 — Rapport des ventes

Lancement, depuis le dossier du projet : `uv run ventes`. Les résultats sont écrits dans `sorties/`.

### Question 8 — `chiffre_par_jour.csv` dans un tableur

Oui, les colonnes sont bien séparées, parce que le fichier utilise le point-virgule. Sur une machine réglée en français, le tableur utilise justement le point-virgule comme séparateur de colonnes, car la virgule y sert de séparateur décimal. Avec la virgule comme séparateur, tout serait dans une seule colonne (ou les colonnes seraient mal coupées).

### Question 9 — Lancer le programme depuis le dossier `src`

Le programme affiche « Fichier des ventes introuvable : donnees/ventes.csv » et s'arrête avec le code 1. Les chemins `donnees/ventes.csv` et `sorties` sont **relatifs au dossier courant**. Depuis `src`, Python cherche `src/donnees/ventes.csv`, qui n'existe pas.

### Question 10 — Deux lancements de suite : résultats en double ?

Non. Les fichiers sont ouverts en mode `"w"` (écriture), qui vide le fichier avant d'écrire. Chaque lancement remplace donc le rapport précédent. Avec le mode `"a"` (ajout), les résultats s'ajouteraient à la fin du fichier et seraient en double.

## TP 10 — Le compte de paiement mobile avec des classes

Lancement : `uv run compte`.

### Question 5 — Pourquoi la propriété `historique` renvoie-t-elle une copie ?

Pour protéger le compte. Si elle renvoyait la liste interne `_historique`, l'appelant pourrait faire `compte.historique.clear()` ou `compte.historique.append(...)` et modifier l'historique sans passer par les méthodes `deposer`, `retirer` ou `transferer`. Avec une copie (`list(self._historique)`), il peut lire et parcourir l'historique, mais ses modifications ne touchent pas le compte.

### Question 9 — `retirer(solde, montant)` contre `compte.retirer(montant)`

C'est la **fonction du chapitre 8** qui peut laisser l'appelant oublier de mettre à jour le solde : elle **renvoie** le nouveau solde, et c'est à l'appelant d'écrire `solde = retirer(solde, montant)`. S'il écrit seulement `retirer(solde, montant)`, le retrait est calculé puis perdu. La **méthode** modifie elle-même `self._solde` : l'oubli devient impossible.

### Question 10 — `compte.solde = 1000000` et `compte._solde = 1000000`

- `compte.solde = 1000000` lève `AttributeError` (« property 'solde' of 'Compte' object has no setter ») : la propriété est en lecture seule.
- `compte._solde = 1000000` **fonctionne** : le solde passe à un million.

Conclusion : Python n'interdit pas vraiment l'accès aux attributs. Le tiret bas `_` est une **convention** qui veut dire « attribut interne, ne pas y toucher depuis l'extérieur ». La propriété empêche les erreurs par mégarde, pas une tricherie volontaire.

### Question 11 — `print` ou `input` dans la classe `Compte` ?

Non, et elle ne doit pas en contenir. La classe s'occupe des règles du compte (solde, frais, plafond) et signale les problèmes par des exceptions. C'est le programme principal qui dialogue avec l'utilisateur. Ainsi, la classe peut servir avec une autre interface (une page web, une application mobile) et se tester sans clavier ni écran.

## TP 11 — La caisse du restaurant universitaire

Lancement : `uv run restaurant`.

### Question 9 — `Boursier` hérite d'`EtudiantRestaurant` : est-ce justifié ?

Oui. Un boursier **est un** étudiant : il en a toutes les caractéristiques, avec un tarif réduit en plus. On y gagne de ne pas répéter le calcul : `Boursier.calculer_prix` appelle `super().calculer_prix(...)` puis divise par deux. Si le tarif étudiant change (par exemple 50 % au lieu de 60 %), le tarif boursier suit automatiquement.

### Question 10 — Héritage ou composition ?

- Entre `Commande` et `Client` : **composition**. Une commande n'**est pas** un client, elle **a** un client (`self.client`).
- Entre `Commande` et `Plat` : **composition** aussi. Une commande **a** une liste de plats (`self.plats`).

### Question 11 — Créer un `Client`, puis supprimer `calculer_prix` de `Visiteur`

- `Client("Ali")` lève `TypeError: Can't instantiate abstract class Client without an implementation for abstract method 'calculer_prix'`. Une classe abstraite ne peut pas être instanciée.
- Sans `calculer_prix` dans `Visiteur`, c'est `Visiteur("Moussa Ibrahim")` qui lève la même `TypeError`. Une classe qui ne redéfinit pas toutes les méthodes abstraites reste abstraite.

Dans les deux cas, l'erreur arrive **dès la création de l'objet**, et non plus tard lors du calcul du prix : l'oubli est repéré tout de suite.

## TP 12 — Le panier d'achats, vérifié par des tests

Lancement des tests : `uv run pytest`. Vérifications : `uv run ruff check`, `uv run ruff format --check`, `uv run mypy src tests`.

### Les trois fautes trouvées par les tests

| # | Test qui échoue | Attendu | Obtenu | Faute | Correction |
|---|---|---|---|---|---|
| 1 | `test_le_taux_de_remise_respecte_les_seuils_inclus[50000-0.1]` (et `test_le_net_deduit_la_remise_au_seuil_de_50000`) | `0.10` (et un net de `45000`) | `0.05` (et `47500`) | Le seuil de 50 000 FCFA n'est pas inclus : `montant > SEUIL_GRANDE_REMISE` | `montant >= SEUIL_GRANDE_REMISE` |
| 2 | `test_ajouter_un_article_deja_present_cumule_les_quantites` | quantité de riz `5` | `2` | `ajouter` remplace la quantité au lieu de l'ajouter à la quantité présente | `self._lignes[nom] = (prix, self.quantite(nom) + quantite)` |
| 3 | `test_retirer_toute_la_quantite_fait_disparaitre_l_article` | `len(panier) == 1` | `2` | Un article dont la quantité tombe à zéro reste dans le panier | Si `quantite == presente`, on supprime la ligne avec `del self._lignes[nom]` |

Après correction, les 25 tests réussissent.

## TP 13 — La bibliothèque : SQLite et PostgreSQL

- Démonstration SQLite : `uv run bibliotheque`
- Tests : `uv run pytest`
- Démonstration PostgreSQL : définir la variable `BIBLIOTHEQUE_POSTGRES` (par exemple sous cmd : `set BIBLIOTHEQUE_POSTGRES=postgresql://utilisateur@localhost/uin_python`), puis `uv run bibliotheque postgres`.

PostgreSQL n'est pas installé sur ma machine : le module `stockage_postgres` est écrit, mais il n'a pas pu être lancé sur un serveur.

### Question 9 — Les modifications pour passer de SQLite à PostgreSQL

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

### Question 11 — Comment empêcher un double emprunt ?

Par **une contrainte de la base** : l'index unique `un_seul_emprunt_en_cours` sur `identifiant_livre`, limité aux lignes `WHERE date_retour IS NULL`. Le code Python traduit l'erreur de la base (`IntegrityError` / `UniqueViolation`) en `LivreDejaEmprunteError`. L'existence du livre est, elle, vérifiée en Python (et par la clé étrangère).

Si deux bibliothécaires enregistraient le même emprunt au même instant :

- avec **seulement un test en Python** (« ce livre est-il déjà sorti ? » puis `INSERT`), les deux pourraient faire le test en même temps, voir tous les deux « libre », puis insérer tous les deux : le livre serait emprunté deux fois ;
- avec **la contrainte de la base**, la base refuse le second `INSERT`, quel que soit le moment : un seul emprunt réussit, l'autre reçoit l'erreur. C'est pour cela que la règle est dans la base.

### Question 12 — Où se trouve le mot de passe de la base ?

Nulle part dans le projet. L'adresse de connexion, avec le mot de passe, est lue dans la variable d'environnement `BIBLIOTHEQUE_POSTGRES`, définie dans le terminal (ou dans le fichier `pgpass` de PostgreSQL). Vérification : `git grep -i password` et `git grep -i mot_de_passe` ne trouvent rien dans les fichiers du dépôt.

## TP 14 — Qualité de l'internet mobile à Niamey (TP noté)

1. Fabriquer les données, une seule fois : `uv run fabriquer_mesures.py`
2. Lancer l'analyse : `uv run analyse.py`. Elle affiche les réponses dans l'ordre des questions et enregistre `debit_par_operateur.png` et `debit_par_heure.png`.
3. Tester : `uv run pytest`. Vérifier : `uv run ruff check`.

Aucune boucle ne parcourt les lignes du tableau : tous les calculs passent par pandas (`groupby`, `pivot_table`, `agg`…).

## TP 15 — Outil de veille de la salle informatique

1. Créer les dépôts d'essai : `uv run preparer.py`
2. Simuler : `uv run veille.py --simulation`
3. Lancer : `uv run veille.py --garder 2 --equipements equipements.csv`
4. Tests : `uv run pytest`

Le journal est écrit dans `journaux/veille.log` et à l'écran. Le code de retour vaut 0 si tout s'est bien passé, 1 si le dossier des dépôts est introuvable (`echo %ERRORLEVEL%` sous cmd, `echo $LASTEXITCODE` sous PowerShell, `echo $?` sous Linux).

### Planification

Sous Linux, ligne de `crontab -e`, toutes les deux minutes :

```
*/2 * * * * cd /home/salima/tp15_veille && /home/salima/.local/bin/uv run veille.py --garder 2 >> journaux/cron.log 2>&1
```

Sous Windows (Planificateur de tâches), en ligne de commande :

```
schtasks /Create /SC MINUTE /MO 2 /TN veille_salle /TR "cmd /c cd /d C:\chemin\vers\tp15_veille && uv run veille.py --garder 2"
```

À la fin de la séance : `crontab -r` sous Linux, ou `schtasks /Delete /TN veille_salle /F` sous Windows.

### Question 11 — Peut-on relancer le script sans dégât ? Même nom de fichier ?

Oui. Au second lancement, les fichiers déjà rangés ne sont plus dans `depots` : il ne reste que les fichiers refusés, qui sont de nouveau signalés. La sauvegarde crée une nouvelle archive datée, et la purge garde seulement les plus récentes.

Les noms commencent par le matricule, donc deux étudiants différents ne peuvent pas avoir le même nom de fichier. Si un fichier du même nom est redéposé (le même étudiant renvoie son `tp3`), la destination existe déjà : le script **refuse** de l'écraser, laisse le nouveau fichier dans `depots` et écrit un avertissement. Sans cette vérification, `shutil.move` écraserait l'ancien fichier sous Linux.

### Question 12 — Quelle ligne serait dangereuse avec une option vide ?

La purge : `destination.glob(...)` suivi de `archive.unlink()`. Avec `--sauvegardes ""`, `Path("")` désigne le **dossier courant**, et la purge supprimerait des archives ailleurs que prévu. De même, un classement vide rangerait les fichiers dans le dossier courant.

Protections :
- la fonction `dossier` refuse toute valeur vide dès la lecture des options (`argparse.ArgumentTypeError`, code de retour 2) ;
- la purge ne supprime que les fichiers qui suivent le motif `classement_*.zip`, jamais les autres ;
- `--garder` vaut 3 par défaut.

### Question 13 — Tests de `ranger_depots` avec `tmp_path`

Voir `tests/test_rangement.py` : rangement par matricule avec refus du nom mal formé, simulation qui ne déplace rien, fichier déjà rangé non écrasé, et purge qui garde les archives récentes.
