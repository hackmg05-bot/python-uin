"""Programme principal : le menu du compte de paiement mobile."""

from tp08_compte.erreurs import CompteError
from tp08_compte.operations import deposer, retirer, transferer
from tp08_compte.saisie import saisir_montant


def afficher_historique(historique: list[str]) -> None:
    """Affiche les opérations réussies."""
    print()
    print("Historique des opérations :")
    for operation in historique:
        print(f"  {operation}")


def main() -> None:
    """Affiche le menu et exécute les opérations demandées."""
    titulaire = "Adam Moussa Salima"
    solde = 0
    historique: list[str] = []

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
                    print(f"Solde de {titulaire} : {solde} FCFA")
                case "2":
                    montant = saisir_montant("Montant à déposer : ")
                    solde = deposer(solde, montant)
                    historique.append(f"Dépôt de {montant} FCFA")
                case "3":
                    montant = saisir_montant("Montant à retirer : ")
                    solde = retirer(solde, montant)
                    historique.append(f"Retrait de {montant} FCFA")
                case "4":
                    numero = input("Numéro du destinataire : ").strip()
                    montant = saisir_montant("Montant à transférer : ")
                    solde = transferer(solde, montant, numero)
                    historique.append(f"Transfert de {montant} FCFA vers {numero}")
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

    afficher_historique(historique)


if __name__ == "__main__":
    main()
