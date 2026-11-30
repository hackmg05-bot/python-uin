"""Suivi du stock de la boutique."""

SEUIL_COMMANDE = 5
LARGEUR = 52

type Article = tuple[str, int, int]


def creer_stock_initial() -> list[Article]:
    """Renvoie le stock de départ : (nom, prix_unitaire, quantite)."""
    return [
        ("Riz 5 kg", 4500, 12),
        ("Sucre 1 kg", 850, 3),
        ("Huile 1 L", 1500, 8),
        ("Lait en poudre", 2500, 2),
        ("Savon", 300, 40),
        ("Thé vert", 600, 15),
    ]


def valeur_article(article: Article) -> int:
    """Renvoie la valeur d'un article : prix unitaire multiplié par la quantité."""
    _, prix_unitaire, quantite = article
    return prix_unitaire * quantite


def valeur_totale(stock: list[Article]) -> int:
    """Renvoie la valeur de tout le stock."""
    total = 0
    for article in stock:
        total += valeur_article(article)
    return total


def articles_a_commander(stock: list[Article], seuil: int) -> list[str]:
    """Renvoie les noms des articles dont la quantité est inférieure au seuil."""
    noms = []
    for nom, _, quantite in stock:
        if quantite < seuil:
            noms.append(nom)
    return noms


def trier_par_valeur(stock: list[Article]) -> list[Article]:
    """Renvoie une nouvelle liste triée de la plus grande valeur à la plus petite."""
    return sorted(stock, key=valeur_article, reverse=True)


def chercher(stock: list[Article], nom: str) -> int | None:
    """Renvoie la position de l'article portant ce nom, sans tenir compte des
    majuscules, ou None s'il est absent."""
    for position, (nom_article, _, _) in enumerate(stock):
        if nom_article.lower() == nom.lower():
            return position
    return None


def ajouter_article(stock: list[Article], article: Article) -> None:
    """Ajoute l'article à la fin du stock, sauf si un article du même nom existe.
    La liste reçue est modifiée."""
    nom, _, _ = article
    if chercher(stock, nom) is None:
        stock.append(article)


def vendre(stock: list[Article], nom: str, quantite: int) -> bool:
    """Diminue la quantité de l'article et renvoie True, ou renvoie False si
    l'article est inconnu ou la quantité insuffisante. La liste reçue est modifiée."""
    position = chercher(stock, nom)
    if position is None:
        return False
    nom_article, prix_unitaire, quantite_en_stock = stock[position]
    if quantite > quantite_en_stock:
        return False
    stock[position] = (nom_article, prix_unitaire, quantite_en_stock - quantite)
    return True


def afficher_stock(stock: list[Article]) -> None:
    """Affiche le stock en colonnes alignées."""
    print()
    print(f"{'N°':<4}{'Article':<18}{'Prix':>8}{'Qté':>6}{'Valeur':>10}")
    print("-" * LARGEUR)
    for numero, article in enumerate(stock, start=1):
        nom, prix_unitaire, quantite = article
        print(
            f"{numero:<4}{nom:<18}{prix_unitaire:>8}{quantite:>6}"
            f"{valeur_article(article):>10}"
        )
    print("-" * LARGEUR)
    print(f"{'Valeur totale du stock':<36}{valeur_totale(stock):>10} FCFA")


def main() -> None:
    """Affiche le menu et exécute les choix de l'utilisateur."""
    stock = creer_stock_initial()

    while True:
        print()
        print("1. Afficher le stock")
        print("2. Afficher le stock trié par valeur")
        print("3. Lister les articles à commander")
        print("4. Enregistrer une vente")
        print("5. Ajouter un article")
        print("0. Quitter")
        choix = input("Votre choix : ").strip()

        match choix:
            case "1":
                afficher_stock(stock)
            case "2":
                afficher_stock(trier_par_valeur(stock))
            case "3":
                noms = articles_a_commander(stock, SEUIL_COMMANDE)
                print(f"À commander (moins de {SEUIL_COMMANDE}) : {', '.join(noms)}")
            case "4":
                nom = input("Article vendu : ").strip()
                quantite = int(input("Quantité : "))
                if vendre(stock, nom, quantite):
                    print("Vente enregistrée.")
                else:
                    print("Vente refusée : article inconnu ou stock insuffisant.")
            case "5":
                nom = input("Nom du nouvel article : ").strip()
                prix_unitaire = int(input("Prix unitaire : "))
                quantite = int(input("Quantité : "))
                if chercher(stock, nom) is None:
                    ajouter_article(stock, (nom, prix_unitaire, quantite))
                    print("Article ajouté.")
                else:
                    print("Cet article existe déjà.")
            case "0":
                print("Fin du programme. Jazakoumoullahou Khayran !")
                break
            case _:
                print("Choix invalide : tapez un chiffre de 0 à 5.")


if __name__ == "__main__":
    main()
