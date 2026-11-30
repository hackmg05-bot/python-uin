"""Programme principal : le menu du compte de paiement mobile."""

from datetime import datetime

from tp10_compte.erreurs import CompteError
from tp10_compte.modeles import Compte
from tp10_compte.saisie import saisir_montant


def main() -> None:
    """Affiche le menu et exécute les opérations demandées sur le compte."""
    compte = Compte("Adam Moussa Salima", "90123456")

    while True:
        print()
        print("1. Consulter le solde")
        print("2. Déposer")
        print("3. Retirer")
        print("4. Transférer")
        print("0. Quitter")
        try:
            choix = input("Votre choix : ").strip()
            match choix:
                case "1":
                    print(compte)
                case "2":
                    montant = saisir_montant("Montant à déposer : ")
                    compte.deposer(montant, datetime.now())
                case "3":
                    montant = saisir_montant("Montant à retirer : ")
                    compte.retirer(montant, datetime.now())
                case "4":
                    numero = input("Numéro du destinataire : ").strip()
                    montant = saisir_montant("Montant à transférer : ")
                    compte.transferer(montant, numero, datetime.now())
                case "0":
                    break
                case _:
                    print("Choix invalide : tapez un chiffre de 0 à 4.")
        except CompteError as erreur:
            print(f"Opération refusée : {erreur}")
        except KeyboardInterrupt:
            print()
            print("Programme interrompu au clavier.")
            break

    print()
    print("Historique des opérations :")
    for operation in compte.historique:
        print(f"  {operation}")


if __name__ == "__main__":
    main()
