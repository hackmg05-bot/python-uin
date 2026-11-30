# TP 1 — Prise en main

## Question 2 — Résultat des commandes uv

`uv --version` :

```uv 0.13.10 (e3e7c1eac 2026-11-24 x86_64-pc-windows-msvc)
```

`uv python list --only-installed` :

```
cpython-3.15.2-windows-x86_64-none    C:\Users\Maïsha\AppData\Local\Programs\Python\Python315\python.exe```

## Question 4 — 2 puissance 64 dans un unsigned long de 64 bits ?

Non. `2 ** 64` vaut 18446744073709551616. Un `unsigned long` de 64 bits va de 0 à 2^64 − 1, soit 18446744073709551615 au maximum. 2^64 dépasse donc d'une unité. En Python, les entiers n'ont pas de limite de taille, c'est pourquoi le calcul fonctionne.

## Question 5 — Guillemet fermant oublié

`print("As-Salamou Aleykoum !)` provoque une **SyntaxError** :

```
SyntaxError: unterminated string literal (detected at line 1)
```

La chaîne de caractères n'est jamais fermée.

## Question 10 — Provoquer des erreurs dans main.py

| Erreur provoquée | Dernière ligne du message | Ligne indiquée |
|---|---|---|
| Suppression du `:` après `if moyenne >= 10` | `SyntaxError: expected ':'` | 11 |
| Ajout d'espaces devant `print("Module :", module)` | `IndentationError: unexpected indent` | 8 |
| `moyene` au lieu de `moyenne` dans le `print` | `NameError: name 'moyene' is not defined. Did you mean: 'moyenne'?` | 9 |

Après chaque essai, l'erreur a été corrigée.
