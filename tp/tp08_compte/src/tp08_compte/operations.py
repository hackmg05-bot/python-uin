"""Opérations sur le solde du compte, sans saisie ni affichage."""

from tp08_compte.erreurs import (
    MontantInvalideError,
    NumeroInvalideError,
    PlafondDepasseError,
    SoldeInsuffisantError,
)

PLAFOND = 2_000_000
TAUX_FRAIS = 0.01


def verifier_montant(montant: int) -> None:
    """Lève MontantInvalideError si le montant est négatif ou nul."""
    if montant <= 0:
        raise MontantInvalideError(f"Le montant doit être positif (reçu : {montant}).")


def deposer(solde: int, montant: int) -> int:
    """Renvoie le nouveau solde après un dépôt.

    Lève MontantInvalideError si le montant est négatif ou nul, et
    PlafondDepasseError si le nouveau solde dépasserait le plafond.
    """
    verifier_montant(montant)
    if solde + montant > PLAFOND:
        raise PlafondDepasseError(f"Le solde dépasserait le plafond de {PLAFOND} FCFA.")
    return solde + montant


def retirer(solde: int, montant: int) -> int:
    """Renvoie le nouveau solde après un retrait, frais de 1 % compris.

    Lève MontantInvalideError si le montant est négatif ou nul, et
    SoldeInsuffisantError si le solde ne couvre pas le montant et les frais.
    """
    verifier_montant(montant)
    necessaire = montant + int(montant * TAUX_FRAIS)
    if necessaire > solde:
        raise SoldeInsuffisantError(
            f"Solde disponible : {solde} FCFA ; montant nécessaire, frais compris : "
            f"{necessaire} FCFA."
        )
    return solde - necessaire


def transferer(solde: int, montant: int, numero: str) -> int:
    """Renvoie le nouveau solde après un transfert vers le numéro indiqué.

    Lève NumeroInvalideError si le numéro ne compte pas huit chiffres, puis les
    mêmes exceptions que retirer.
    """
    if len(numero) != 8 or not numero.isdigit():
        raise NumeroInvalideError(f"Le numéro {numero} doit compter huit chiffres.")
    return retirer(solde, montant)
