"""Exceptions du compte de paiement mobile."""


class CompteError(Exception):
    """Erreur du compte ; ancêtre de toutes les autres."""


class MontantInvalideError(CompteError):
    """Le montant est négatif ou nul."""


class SoldeInsuffisantError(CompteError):
    """Le solde ne couvre pas le montant demandé, frais compris."""


class PlafondDepasseError(CompteError):
    """L'opération ferait dépasser le plafond du compte."""


class NumeroInvalideError(CompteError):
    """Le numéro du destinataire ne compte pas huit chiffres."""
