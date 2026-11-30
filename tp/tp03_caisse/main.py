SEUIL_REMISE_10 = 50000
SEUIL_REMISE_5 = 20000
TAUX_REMISE_10 = 0.10
TAUX_REMISE_5 = 0.05
TAUX_FRAIS_MOBILE = 0.01
LARGEUR = 46

montant_total = 0
nombre_articles = 0

print("=" * LARGEUR)
print(f"{'Article':<20}{'Qté':>5}{'P.U.':>10}{'Montant':>11}")
print("=" * LARGEUR)

while True:
    article = input("Article (Entrée pour terminer) : ").strip().upper()
    if article == "":
        break

    prix_unitaire = int(input("Prix unitaire : "))
    quantite = int(input("Quantité : "))
    if prix_unitaire <= 0 or quantite <= 0:
        print("Prix ou quantité invalide : article ignoré.")
        continue

    montant = prix_unitaire * quantite
    montant_total += montant
    nombre_articles += 1

    prix_texte = f"{prix_unitaire:_}".replace("_", " ")
    montant_texte = f"{montant:_}".replace("_", " ")
    print(f"{article:<20}{quantite:>5}{prix_texte:>10}{montant_texte:>11}")

if nombre_articles == 0:
    print("Aucun article saisi : pas de ticket.")
else:
    if montant_total >= SEUIL_REMISE_10:
        taux_remise = TAUX_REMISE_10
    elif montant_total >= SEUIL_REMISE_5:
        taux_remise = TAUX_REMISE_5
    else:
        taux_remise = 0
    remise = int(montant_total * taux_remise)
    net_a_payer = montant_total - remise

    while True:
        mode = input("Mode de paiement (E, M ou C) : ").strip().upper()
        if mode == "E" or mode == "M" or mode == "C":
            break
        print("Réponse invalide : tapez E, M ou C.")

    frais = 0
    match mode:
        case "E":
            print("Paiement en espèces.")
        case "M":
            frais = int(net_a_payer * TAUX_FRAIS_MOBILE)
            net_a_payer += frais
            print("Paiement mobile : frais de 1 % ajoutés.")
        case "C":
            print("Montant inscrit au cahier du client.")

    brut_texte = f"{montant_total:_}".replace("_", " ")
    remise_texte = f"{remise:_}".replace("_", " ")
    frais_texte = f"{frais:_}".replace("_", " ")
    net_texte = f"{net_a_payer:_}".replace("_", " ")

    print("-" * LARGEUR)
    print(f"{'Nombre d’articles':<25}: {nombre_articles:>10}")
    print(f"{'Montant brut':<25}: {brut_texte:>10} FCFA")
    print(f"{'Remise':<25}: {remise_texte:>10} FCFA")
    print(f"{'Frais':<25}: {frais_texte:>10} FCFA")
    print(f"{'NET À PAYER':<25}: {net_texte:>10} FCFA")
    print("=" * LARGEUR)
