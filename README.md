# Programmation Python — UIN 2026-2027

Travaux du cours de Programmation Python (M. M. S. Boureima), chapitres 1 à 6.

## Structure du dépôt

```
fil_rouge/
    scolarite/        application de scolarité (étapes 1 à 6)
tp/
    tp01_prise_en_main/
    tp02_ticket/
    tp03_caisse/
    tp04_caisse_fonctions/
    tp05_stock/
    tp06_ventes/
README.md
```

## Lancer un programme

```
cd tp/tp01_prise_en_main
uv run main.py
```

ou, sans uv : `python main.py`


## Fil rouge

Application `scolarite` : chaque étape du cours (chapitres 1 à 6) a remplacé le contenu de `fil_rouge/scolarite/main.py`. L'historique Git montre les six étapes.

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