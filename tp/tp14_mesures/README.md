# TP 14 — Qualité de l'internet mobile à Niamey (TP noté)

1. Fabriquer les données, une seule fois : `uv run fabriquer_mesures.py`
2. Lancer l'analyse : `uv run analyse.py`. Elle affiche les réponses dans l'ordre des questions et enregistre `debit_par_operateur.png` et `debit_par_heure.png`.
3. Tester : `uv run pytest`. Vérifier : `uv run ruff check`.

Aucune boucle ne parcourt les lignes du tableau : tous les calculs passent par pandas (`groupby`, `pivot_table`, `agg`…).
