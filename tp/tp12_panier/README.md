# TP 12 — Le panier d'achats, vérifié par des tests

Lancement des tests : `uv run pytest`. Vérifications : `uv run ruff check`, `uv run ruff format --check`, `uv run mypy src tests`.

## Les trois fautes trouvées par les tests

| # | Test qui échoue | Attendu | Obtenu | Faute | Correction |
|---|---|---|---|---|---|
| 1 | `test_le_taux_de_remise_respecte_les_seuils_inclus[50000-0.1]` (et `test_le_net_deduit_la_remise_au_seuil_de_50000`) | `0.10` (et un net de `45000`) | `0.05` (et `47500`) | Le seuil de 50 000 FCFA n'est pas inclus : `montant > SEUIL_GRANDE_REMISE` | `montant >= SEUIL_GRANDE_REMISE` |
| 2 | `test_ajouter_un_article_deja_present_cumule_les_quantites` | quantité de riz `5` | `2` | `ajouter` remplace la quantité au lieu de l'ajouter à la quantité présente | `self._lignes[nom] = (prix, self.quantite(nom) + quantite)` |
| 3 | `test_retirer_toute_la_quantite_fait_disparaitre_l_article` | `len(panier) == 1` | `2` | Un article dont la quantité tombe à zéro reste dans le panier | Si `quantite == presente`, on supprime la ligne avec `del self._lignes[nom]` |

Après correction, les 25 tests réussissent.
