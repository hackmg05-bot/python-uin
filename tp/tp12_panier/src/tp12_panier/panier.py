"""Caisse de la boutique : remises, frais de paiement et panier d'achats."""

SEUIL_GRANDE_REMISE = 50_000
SEUIL_PETITE_REMISE = 20_000


class PanierError(Exception):
    """Erreur de gestion du panier ; ancêtre des autres."""


class ArticleAbsentError(PanierError):
    """L'article ne figure pas dans le panier."""


class QuantiteInvalideError(PanierError):
    """La quantité ou le prix n'est pas acceptable."""


def calculer_taux_remise(montant: int) -> float:
    """Renvoie le taux de remise accordé pour un montant d'achats.

    Le taux vaut 0.10 à partir de 50 000 FCFA, 0.05 à partir de 20 000 FCFA,
    et 0 en dessous. Les seuils sont inclus.
    """
    if montant >= SEUIL_GRANDE_REMISE:
        return 0.10
    if montant >= SEUIL_PETITE_REMISE:
        return 0.05
    return 0.0


def calculer_frais(montant: int, mode: str) -> int:
    """Renvoie les frais de paiement, en francs.

    Le mode "E" (espèces) est sans frais ; le mode "M" (paiement mobile)
    coûte 1 % du montant, arrondi au franc inférieur. La lettre est acceptée
    en minuscule. Tout autre mode lève ValueError.
    """
    match mode.upper():
        case "E":
            return 0
        case "M":
            return montant // 100
        case _:
            raise ValueError(f"Mode de paiement inconnu : {mode}.")


class Panier:
    """Les achats d'un client : pour chaque article, un prix unitaire et une quantité."""

    def __init__(self) -> None:
        self._lignes: dict[str, tuple[int, int]] = {}

    def __len__(self) -> int:
        """Le nombre d'articles différents présents dans le panier."""
        return len(self._lignes)

    def quantite(self, nom: str) -> int:
        """Renvoie la quantité de cet article dans le panier, 0 s'il n'y figure pas."""
        if nom not in self._lignes:
            return 0
        return self._lignes[nom][1]

    def ajouter(self, nom: str, prix: int, quantite: int = 1) -> None:
        """Ajoute un article au panier.

        Si l'article y figure déjà, la quantité s'ajoute à la quantité présente.
        Un prix ou une quantité négatifs ou nuls lèvent QuantiteInvalideError.
        """
        if prix <= 0 or quantite <= 0:
            raise QuantiteInvalideError(f"Prix ou quantité incorrects pour {nom}.")
        self._lignes[nom] = (prix, self.quantite(nom) + quantite)

    def retirer(self, nom: str, quantite: int = 1) -> None:
        """Retire une quantité d'un article.

        Un article dont la quantité tombe à zéro disparaît du panier.
        Lève ArticleAbsentError si l'article ne figure pas dans le panier, et
        QuantiteInvalideError si la quantité demandée dépasse la quantité présente.
        """
        if nom not in self._lignes:
            raise ArticleAbsentError(f"{nom} ne figure pas dans le panier.")
        prix, presente = self._lignes[nom]
        if quantite > presente:
            raise QuantiteInvalideError(
                f"Il n'y a que {presente} {nom} dans le panier."
            )
        if quantite == presente:
            del self._lignes[nom]
        else:
            self._lignes[nom] = (prix, presente - quantite)

    def calculer_total(self) -> int:
        """Renvoie le montant des achats, avant remise."""
        return sum(prix * quantite for prix, quantite in self._lignes.values())

    def calculer_net(self) -> int:
        """Renvoie le montant à payer, remise déduite et arrondie au franc."""
        total = self.calculer_total()
        return total - round(total * calculer_taux_remise(total))
