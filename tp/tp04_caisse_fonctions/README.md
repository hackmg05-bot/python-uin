# TP 4 — Caisse réorganisée en fonctions

## Question 11 — Essai de calculer_remise dans le mode interactif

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
