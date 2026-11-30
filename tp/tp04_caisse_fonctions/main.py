"""Caisse de la boutique, réorganisée en fonctions."""

SEUIL_REMISE_10 = 50000
SEUIL_REMISE_5 = 20000
TAUX_REMISE_10 = 0.10
TAUX_REMISE_5 = 0.05
TAUX_FRAIS_MOBILE = 0.01
LARGEUR = 46


def calculer_taux_remise(montant: int) -> float:
    """Renvoie le taux de remise selon le montant total."""
    if montant >= SEUIL_REMISE_10:
        return TAUX_REMISE_10
    if montant >= SEUIL_REMISE_5:
        return TAUX_REMISE_5
    return 0


def calculer_remise(montant: int) -> int:
    """Renvoie la remise en francs, arrondie vers le bas."""
    return int(montant * calculer_taux_remise(montant))


def calculer_frais(net: int, mode: str) -> int:
    """Renvoie les frais du mode de paiement : 1 % en paiement mobile, 0 sinon."""
    if mode == "M":
        return int(net * TAUX_FRAIS_MOBILE)
    return 0


def formater_montant(montant: int) -> str:
    """Renvoie le montant avec une espace entre les milliers, suivi de FCFA."""
    return f"{montant:_}".replace("_", " ") + " FCFA"


def saisir_entier_positif(message: str) -> int:
    """Redemande un entier tant qu'il n'est pas strictement positif."""
    while True:
        valeur = int(input(message))
        if valeur > 0:
            return valeur
        print("La valeur doit être strictement positive.")


def saisir_mode_paiement() -> str:
    """Demande le mode de paiement et renvoie "E", "M" ou "C"."""
    while True:
        mode = input("Mode de paiement (E, M ou C) : ").strip().upper()
        if mode == "E" or mode == "M" or mode == "C":
            return mode
        print("Réponse invalide : tapez E, M ou C.")


def afficher_ligne(article: str, quantite: int, prix_unitaire: int) -> None:
    """Affiche une ligne alignée du ticket."""
    prix_texte = f"{prix_unitaire:_}".replace("_", " ")
    montant_texte = f"{prix_unitaire * quantite:_}".replace("_", " ")
    print(f"{article:<20}{quantite:>5}{prix_texte:>10}{montant_texte:>11}")


def afficher_recapitulatif(
    nombre_articles: int, montant_brut: int, remise: int, frais: int, net: int
) -> None:
    """Affiche le bas du ticket."""
    print("-" * LARGEUR)
    print(f"{'Nombre d’articles':<25}: {nombre_articles:>10}")
    print(f"{'Montant brut':<25}: {formater_montant(montant_brut):>15}")
    print(f"{'Remise':<25}: {formater_montant(remise):>15}")
    print(f"{'Frais':<25}: {formater_montant(frais):>15}")
    print(f"{'NET À PAYER':<25}: {formater_montant(net):>15}")
    print("=" * LARGEUR)


def main() -> None:
    """Saisit les articles, puis affiche le ticket de caisse."""
    montant_total = 0
    nombre_articles = 0

    print("=" * LARGEUR)
    print(f"{'Article':<20}{'Qté':>5}{'P.U.':>10}{'Montant':>11}")
    print("=" * LARGEUR)

    while True:
        article = input("Article (Entrée pour terminer) : ").strip().upper()
        if article == "":
            break
        prix_unitaire = saisir_entier_positif("Prix unitaire : ")
        quantite = saisir_entier_positif("Quantité : ")
        afficher_ligne(article, quantite, prix_unitaire)
        montant_total += prix_unitaire * quantite
        nombre_articles += 1

    if nombre_articles == 0:
        print("Aucun article saisi : pas de ticket.")
        return

    remise = calculer_remise(montant_total)
    net = montant_total - remise
    mode = saisir_mode_paiement()
    frais = calculer_frais(net, mode)
    net += frais

    match mode:
        case "E":
            print("Paiement en espèces.")
        case "M":
            print("Paiement mobile : frais de 1 % ajoutés.")
        case "C":
            print("Montant inscrit au cahier du client.")

    afficher_recapitulatif(nombre_articles, montant_total, remise, frais, net)


if __name__ == "__main__":
    main()
