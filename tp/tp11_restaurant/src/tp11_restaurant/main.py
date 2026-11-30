"""Programme principal : la même commande pour trois sortes de clients."""

from tp11_restaurant.modeles import (
    Boursier,
    Categorie,
    Client,
    Commande,
    DeuxiemePlatError,
    EtudiantRestaurant,
    Plat,
    Visiteur,
)


def creer_menu() -> list[Plat]:
    """Renvoie les six plats de la carte du jour."""
    return [
        Plat("Salade de crudités", Categorie.ENTREE, 400),
        Plat("Riz sauce arachide", Categorie.PLAT, 1000),
        Plat("Couscous au mouton", Categorie.PLAT, 1200),
        Plat("Yaourt", Categorie.DESSERT, 300),
        Plat("Bissap", Categorie.BOISSON, 250),
        Plat("Eau minérale", Categorie.BOISSON, 200),
    ]


def main() -> None:
    """Passe la même commande pour un visiteur, un étudiant et un boursier."""
    menu = creer_menu()
    clients: list[Client] = [
        Visiteur("Moussa Ibrahim"),
        EtudiantRestaurant("Adam Moussa Salima"),
        Boursier("Kader Seyni"),
    ]
    choix = [menu[0], menu[1], menu[3], menu[4]]

    for client in clients:
        commande = Commande(client)
        for plat in choix:
            commande.ajouter(plat)
        try:
            commande.ajouter(menu[2])
        except DeuxiemePlatError as erreur:
            print(f"Refusé : {erreur}")

        print(f"Commande de {client.decrire()} - {len(commande)} plats")
        for plat in commande.plats:
            print(
                f"  {plat.nom:<22}{plat.categorie:<10}{client.calculer_prix(plat.prix):>6} FCFA"
            )
        print(f"  {'Total':<32}{commande.calculer_total():>6} FCFA")
        print()


if __name__ == "__main__":
    main()
