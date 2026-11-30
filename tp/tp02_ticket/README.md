# TP 2 — Ticket de caisse

## Question 5 — On saisit 850,5 pour le prix

Dernière ligne du message :

```
ValueError: invalid literal for int() with base 10: '850,5'
```

`int()` ne sait convertir qu'un texte qui représente un nombre entier. `850,5` contient une virgule (et en Python le séparateur décimal est le point) : la conversion échoue et le programme s'arrête.

## Question 6 — On retire `int(…)` autour de la quantité et on saisit 6

Oui, le programme s'arrête, mais pas tout de suite. La quantité reste la chaîne `"6"`.

- Ligne du montant brut : `prix_unitaire * quantite` fait `850 * "6"`. Multiplier une chaîne par un entier est permis : cela répète la chaîne 850 fois. Pas d'erreur ici.
- Ligne de la remise : `montant_brut * TAUX_REMISE` multiplie cette chaîne par `0.05`. C'est interdit, d'où :

```
TypeError: can't multiply sequence by non-int of type 'float'
```

La conversion `int(…)` a ensuite été remise.
