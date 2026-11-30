# TP 3 — Caisse à plusieurs articles

## Question 7 — while ou for pour la saisie des articles ?

`while`, car on ne connaît pas à l'avance le nombre d'articles : la saisie s'arrête seulement quand l'utilisateur valide un nom vide.

## Question 8 — Nom vide dès le premier article

Sans précaution, le programme afficherait un récapitulatif vide (0 article, 0 FCFA) et demanderait quand même le mode de paiement, ce qui n'a pas de sens. Le programme a été corrigé : s'il n'y a aucun article, il affiche `Aucun article saisi : pas de ticket.` et s'arrête.
