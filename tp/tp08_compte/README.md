# TP 8 — Compte de paiement mobile

Lancement : `uv run compte`.

## Question 8 — Qui lève l'exception, et qui la capture ?

| Essai | Exception | Levée par | Capturée par |
|---|---|---|---|
| Montant en lettres (`mille`) | `ValueError` | `int()`, dans `saisir_montant` | `saisir_montant`, qui redemande |
| Montant négatif (`-500`) | `MontantInvalideError` | `verifier_montant`, appelée par `deposer` ou `retirer` | `main` (`except CompteError`) |
| Retrait supérieur au solde | `SoldeInsuffisantError` | `retirer` | `main` (`except CompteError`) |
| Numéro de sept chiffres | `NumeroInvalideError` | `transferer` | `main` (`except CompteError`) |
| Ctrl+C | `KeyboardInterrupt` | Python, pendant un `input` | `main` (`except KeyboardInterrupt`), qui affiche l'historique et termine proprement |

## Question 9 — `except Exception` à la place de `except CompteError`

Avec une faute de frappe dans `retirer` (par exemple `montnt` au lieu de `montant`), Python lève une `NameError`.

- **Avec `except Exception`** : l'utilisateur voit seulement « Opération refusée : name 'montnt' is not defined » et le menu revient. On ne voit ni le fichier ni la ligne : le bug est caché et le programme continue comme si de rien n'était.
- **Avec `except CompteError`** (avant) : la `NameError` n'est pas capturée. Le programme s'arrête avec la trace complète, qui indique le fichier et la ligne de la faute.

Conclusion : on ne capture que les erreurs que l'on sait traiter (celles de l'application). Une faute de programmation doit arrêter le programme pour être vue et corrigée.
