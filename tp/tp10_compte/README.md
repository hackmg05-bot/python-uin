# TP 10 — Le compte de paiement mobile avec des classes

Lancement : `uv run compte`.

## Question 5 — Pourquoi la propriété `historique` renvoie-t-elle une copie ?

Pour protéger le compte. Si elle renvoyait la liste interne `_historique`, l'appelant pourrait faire `compte.historique.clear()` ou `compte.historique.append(...)` et modifier l'historique sans passer par les méthodes `deposer`, `retirer` ou `transferer`. Avec une copie (`list(self._historique)`), il peut lire et parcourir l'historique, mais ses modifications ne touchent pas le compte.

## Question 9 — `retirer(solde, montant)` contre `compte.retirer(montant)`

C'est la **fonction du chapitre 8** qui peut laisser l'appelant oublier de mettre à jour le solde : elle **renvoie** le nouveau solde, et c'est à l'appelant d'écrire `solde = retirer(solde, montant)`. S'il écrit seulement `retirer(solde, montant)`, le retrait est calculé puis perdu. La **méthode** modifie elle-même `self._solde` : l'oubli devient impossible.

## Question 10 — `compte.solde = 1000000` et `compte._solde = 1000000`

- `compte.solde = 1000000` lève `AttributeError` (« property 'solde' of 'Compte' object has no setter ») : la propriété est en lecture seule.
- `compte._solde = 1000000` **fonctionne** : le solde passe à un million.

Conclusion : Python n'interdit pas vraiment l'accès aux attributs. Le tiret bas `_` est une **convention** qui veut dire « attribut interne, ne pas y toucher depuis l'extérieur ». La propriété empêche les erreurs par mégarde, pas une tricherie volontaire.

## Question 11 — `print` ou `input` dans la classe `Compte` ?

Non, et elle ne doit pas en contenir. La classe s'occupe des règles du compte (solde, frais, plafond) et signale les problèmes par des exceptions. C'est le programme principal qui dialogue avec l'utilisateur. Ainsi, la classe peut servir avec une autre interface (une page web, une application mobile) et se tester sans clavier ni écran.
