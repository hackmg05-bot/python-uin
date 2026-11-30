"""Analyse des ventes de la semaine de la boutique."""

SEUIL_GROSSE_VENTE = 3000

type Vente = tuple[str, str, str, int, int]


def creer_ventes() -> list[Vente]:
    """Renvoie les ventes de la semaine : (jour, client, article, quantite, prix_unitaire)."""
    return [
        ("lundi", "Oumarou", "riz", 5, 600),
        ("lundi", "Mariama", "sucre", 2, 850),
        ("mardi", "Oumarou", "huile", 1, 1500),
        ("mardi", "Farida", "riz", 10, 600),
        ("mercredi", "Mariama", "riz", 3, 600),
        ("mercredi", "Oumarou", "sucre", 4, 850),
        ("jeudi", "Hamza", "lait", 6, 500),
        ("jeudi", "Farida", "huile", 2, 1500),
        ("vendredi", "Oumarou", "lait", 2, 500),
        ("vendredi", "Mariama", "huile", 1, 1500),
    ]


def chiffre_par_article(ventes: list[Vente]) -> dict[str, int]:
    """Renvoie le montant total vendu pour chaque article."""
    chiffres: dict[str, int] = {}
    for _, _, article, quantite, prix_unitaire in ventes:
        chiffres[article] = chiffres.get(article, 0) + quantite * prix_unitaire
    return chiffres


def chiffre_par_client(ventes: list[Vente]) -> dict[str, int]:
    """Renvoie le montant total dépensé par chaque client."""
    chiffres: dict[str, int] = {}
    for _, client, _, quantite, prix_unitaire in ventes:
        chiffres[client] = chiffres.get(client, 0) + quantite * prix_unitaire
    return chiffres


def articles_par_client(ventes: list[Vente]) -> dict[str, list[str]]:
    """Renvoie, pour chaque client, la liste triée et sans doublon de ses articles."""
    achats: dict[str, set[str]] = {}
    for _, client, article, _, _ in ventes:
        if client not in achats:
            achats[client] = set()
        achats[client].add(article)
    return {client: sorted(articles) for client, articles in achats.items()}


def clients_du_jour(ventes: list[Vente], jour: str) -> set[str]:
    """Renvoie l'ensemble des clients venus ce jour-là."""
    return {client for jour_vente, client, _, _, _ in ventes if jour_vente == jour}


def clients_fideles(ventes: list[Vente], jours: list[str]) -> set[str]:
    """Renvoie les clients venus chacun des jours de la liste."""
    if not jours:
        return set()
    fideles = clients_du_jour(ventes, jours[0])
    for jour in jours[1:]:
        fideles = fideles & clients_du_jour(ventes, jour)
    return fideles


def grosses_ventes(ventes: list[Vente]) -> list[Vente]:
    """Renvoie les ventes dont le montant dépasse SEUIL_GROSSE_VENTE."""
    return [vente for vente in ventes if vente[3] * vente[4] > SEUIL_GROSSE_VENTE]


def articles_vendus(ventes: list[Vente]) -> set[str]:
    """Renvoie l'ensemble des articles vendus."""
    return {article for _, _, article, _, _ in ventes}


def prix_par_article(ventes: list[Vente]) -> dict[str, int]:
    """Renvoie le dictionnaire associant à chaque article son prix unitaire."""
    return {article: prix_unitaire for _, _, article, _, prix_unitaire in ventes}


def meilleur_client(ventes: list[Vente]) -> str:
    """Renvoie le nom du client qui a le plus dépensé."""
    meilleur = ""
    montant_max = 0
    for client, montant in chiffre_par_client(ventes).items():
        if montant > montant_max:
            meilleur = client
            montant_max = montant
    return meilleur


def main() -> None:
    """Affiche le bilan des ventes de la semaine."""
    ventes = creer_ventes()

    print("Chiffre d'affaires par article")
    chiffres = chiffre_par_article(ventes)
    for article, montant in sorted(
        chiffres.items(), key=lambda couple: couple[1], reverse=True
    ):
        print(f"  {article:<10}{montant:>8} FCFA")

    print()
    client = meilleur_client(ventes)
    print(f"Meilleur client : {client} ({chiffre_par_client(ventes)[client]} FCFA)")

    print()
    print("Articles achetés par client")
    for client, articles in articles_par_client(ventes).items():
        print(f"  {client:<10}: {', '.join(articles)}")

    print()
    fideles = clients_fideles(ventes, ["lundi", "mardi", "mercredi"])
    print(f"Clients venus lundi, mardi et mercredi : {', '.join(sorted(fideles))}")


if __name__ == "__main__":
    main()
