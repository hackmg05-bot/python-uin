# TP 11 — La caisse du restaurant universitaire

Lancement : `uv run restaurant`.

## Question 9 — `Boursier` hérite d'`EtudiantRestaurant` : est-ce justifié ?

Oui. Un boursier **est un** étudiant : il en a toutes les caractéristiques, avec un tarif réduit en plus. On y gagne de ne pas répéter le calcul : `Boursier.calculer_prix` appelle `super().calculer_prix(...)` puis divise par deux. Si le tarif étudiant change (par exemple 50 % au lieu de 60 %), le tarif boursier suit automatiquement.

## Question 10 — Héritage ou composition ?

- Entre `Commande` et `Client` : **composition**. Une commande n'**est pas** un client, elle **a** un client (`self.client`).
- Entre `Commande` et `Plat` : **composition** aussi. Une commande **a** une liste de plats (`self.plats`).

## Question 11 — Créer un `Client`, puis supprimer `calculer_prix` de `Visiteur`

- `Client("Ali")` lève `TypeError: Can't instantiate abstract class Client without an implementation for abstract method 'calculer_prix'`. Une classe abstraite ne peut pas être instanciée.
- Sans `calculer_prix` dans `Visiteur`, c'est `Visiteur("Moussa Ibrahim")` qui lève la même `TypeError`. Une classe qui ne redéfinit pas toutes les méthodes abstraites reste abstraite.

Dans les deux cas, l'erreur arrive **dès la création de l'objet**, et non plus tard lors du calcul du prix : l'oubli est repéré tout de suite.
