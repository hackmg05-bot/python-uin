"""Exceptions de la bibliothèque."""


class BibliothequeError(Exception):
    """Erreur de la bibliothèque ; ancêtre des autres."""


class LivreInconnuError(BibliothequeError):
    """Aucun livre ne porte cet identifiant."""


class LivreDejaEmprunteError(BibliothequeError):
    """Le livre est déjà emprunté et n'a pas été rendu."""


class LivreNonEmprunteError(BibliothequeError):
    """Le livre n'est pas en cours d'emprunt : il ne peut pas être rendu."""
