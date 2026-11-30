NOM_BOUTIQUE = "ALIMENTATION AL BARAKA"
TAUX_REMISE = 0.05
LARGEUR = 36

client = " ".join(input("Nom du client : ").split()).title()
article = input("Nom de l'article : ").strip().upper()
prix_unitaire = int(input("Prix unitaire (FCFA) : "))
quantite = int(input("Quantité : "))

montant_brut = prix_unitaire * quantite
# int() supprime les décimales : la remise reste un nombre entier de francs,
# arrondi vers le bas, sans les surprises de round() sur les demis.
remise = int(montant_brut * TAUX_REMISE)
net_a_payer = montant_brut - remise

prix_texte = f"{prix_unitaire:>9_}".replace("_", " ")
brut_texte = f"{montant_brut:>9_}".replace("_", " ")
remise_texte = f"{remise:>9_}".replace("_", " ")
net_texte = f"{net_a_payer:>9_}".replace("_", " ")
libelle_remise = f"Remise ({TAUX_REMISE * 100:.0f} %)"

print()
print("=" * LARGEUR)
print(f"{NOM_BOUTIQUE:^36}")
print("=" * LARGEUR)
print(f"Client : {client}")
print("-" * LARGEUR)
print(f"{'Article':<19}: {article}")
print(f"{'Prix unitaire':<19}: {prix_texte} FCFA")
print(f"{'Quantité':<19}: {quantite:>9}")
print(f"{'Montant brut':<19}: {brut_texte} FCFA")
print(f"{libelle_remise:<19}: {remise_texte} FCFA")
print("-" * LARGEUR)
print(f"{'NET À PAYER':<19}: {net_texte} FCFA")
print("=" * LARGEUR)
print("  Jazakoumoullahou Khayran !")
