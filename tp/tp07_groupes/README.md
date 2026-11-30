# TP 7 — Groupes du projet intégrateur

Lancement : `uv run groupes` (groupes de 3) ou `uv run groupes 4`.

## Question 8 — Les groupes changent-ils ? Et avec `random.seed` ?

Oui : à chaque lancement, `random.sample` mélange les noms différemment, donc les groupes changent.
Avec un appel à `random.seed(2026)` au début de `main`, le mélange devient identique à chaque lancement.

- On fixe la graine pour **reproduire** un résultat : un test, un débogage, ou pour pouvoir montrer comment un tirage a été obtenu.
- On ne la fixe **surtout pas** pour le vrai tirage au sort des groupes : il deviendrait prévisible, et donc plus vraiment au hasard.

## Question 9 — Pourquoi `jours_restants` reçoit-elle la date du jour en paramètre ?

Pour que la fonction donne toujours le même résultat avec les mêmes arguments. On peut ainsi la tester avec une date fixe (par exemple `jours_restants(date(2026, 12, 21), date(2026, 12, 7))` doit valoir 14), alors qu'un appel à `date.today()` à l'intérieur changerait le résultat chaque jour. La fonction reste un calcul pur : c'est `main` qui lit la date du jour.
