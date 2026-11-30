# TP 5 — Suivi du stock

## Question 8 — Comment mettre à jour la quantité, puisqu'un tuple ne se modifie pas ?

On ne modifie pas le tuple : on en fabrique un nouveau, avec la nouvelle quantité, et on le met à la place de l'ancien dans la liste :

```python
stock[position] = (nom_article, prix_unitaire, quantite_en_stock - quantite)
```

La liste, elle, est modifiable.

## Question 10 — sort ou sorted dans trier_par_valeur ?

`sorted`. Il renvoie une **nouvelle** liste triée et laisse le stock dans son ordre d'origine, comme le demande l'énoncé. Avec `sort`, la liste `stock` aurait été triée sur place (l'ordre d'origine serait perdu), et `sort` renvoie `None` : la fonction n'aurait rien renvoyé d'utile.

## Question 11 — vendre modifie-t-elle la liste reçue ?

Oui : elle remplace l'article vendu dans la liste reçue. Sa docstring le précise : « La liste reçue est modifiée. »
