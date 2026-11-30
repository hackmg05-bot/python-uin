"""Les classes du compte de paiement mobile : Operation et Compte."""

from datetime import datetime

from tp10_compte.erreurs import (
    MontantInvalideError,
    NumeroInvalideError,
    PlafondDepasseError,
    SoldeInsuffisantError,
)


class Operation:
    """Une opération réussie : sa nature, son montant, ses frais et son instant."""

    def __init__(
        self, nature: str, montant: int, frais: int, instant: datetime
    ) -> None:
        self.nature = nature
        self.montant = montant
        self.frais = frais
        self.instant = instant

    def __repr__(self) -> str:
        return (
            f"Operation({self.nature!r}, {self.montant}, {self.frais}, "
            f"{self.instant!r})"
        )

    def __str__(self) -> str:
        return (
            f"{self.instant:%d/%m/%Y %H:%M} {self.nature:<10}"
            f"{self.montant:>10} FCFA (frais : {self.frais} FCFA)"
        )


class Compte:
    """Un compte de paiement mobile : titulaire, numéro, solde et historique."""

    TAUX_FRAIS = 0.01
    PLAFOND = 2_000_000

    def __init__(self, titulaire: str, numero: str) -> None:
        if not Compte.numero_est_valide(numero):
            raise NumeroInvalideError(f"Le numéro {numero} doit compter huit chiffres.")
        self.titulaire = titulaire
        self._numero = numero
        self._solde = 0
        self._historique: list[Operation] = []

    @staticmethod
    def numero_est_valide(numero: str) -> bool:
        """Indique si le numéro compte exactement huit chiffres."""
        return len(numero) == 8 and numero.isdigit()

    @property
    def numero(self) -> str:
        """Le numéro du compte, en lecture seule."""
        return self._numero

    @property
    def solde(self) -> int:
        """Le solde, en lecture seule : il ne change que par les opérations."""
        return self._solde

    @property
    def historique(self) -> list[Operation]:
        """Une copie de la liste des opérations réussies."""
        return list(self._historique)

    def _verifier_montant(self, montant: int) -> None:
        """Lève MontantInvalideError si le montant est négatif ou nul."""
        if montant <= 0:
            raise MontantInvalideError(
                f"Le montant doit être positif (reçu : {montant})."
            )

    def deposer(self, montant: int, instant: datetime) -> None:
        """Ajoute le montant au solde.

        Lève MontantInvalideError ou PlafondDepasseError.
        """
        self._verifier_montant(montant)
        if self._solde + montant > self.PLAFOND:
            raise PlafondDepasseError(
                f"Le solde dépasserait le plafond de {self.PLAFOND} FCFA."
            )
        self._solde += montant
        self._historique.append(Operation("dépôt", montant, 0, instant))

    def retirer(self, montant: int, instant: datetime, nature: str = "retrait") -> None:
        """Retire le montant du solde, avec des frais de 1 %.

        Lève MontantInvalideError ou SoldeInsuffisantError.
        """
        self._verifier_montant(montant)
        frais = int(montant * self.TAUX_FRAIS)
        if montant + frais > self._solde:
            raise SoldeInsuffisantError(
                f"Solde disponible : {self._solde} FCFA ; montant nécessaire, "
                f"frais compris : {montant + frais} FCFA."
            )
        self._solde -= montant + frais
        self._historique.append(Operation(nature, montant, frais, instant))

    def transferer(self, montant: int, numero: str, instant: datetime) -> None:
        """Transfère le montant vers un autre numéro, avec des frais de 1 %.

        Lève NumeroInvalideError, puis les mêmes exceptions que retirer.
        """
        if not Compte.numero_est_valide(numero):
            raise NumeroInvalideError(f"Le numéro {numero} doit compter huit chiffres.")
        self.retirer(montant, instant, "transfert")

    def __repr__(self) -> str:
        return f"Compte({self.titulaire!r}, {self.numero!r})"

    def __str__(self) -> str:
        return f"Compte {self.numero} de {self.titulaire} : {self.solde} FCFA"

    def __eq__(self, autre: object) -> bool:
        if not isinstance(autre, Compte):
            return NotImplemented
        return self.numero == autre.numero
