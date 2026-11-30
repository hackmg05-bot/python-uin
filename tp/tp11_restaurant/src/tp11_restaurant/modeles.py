"""Plats, clients et commandes du restaurant universitaire."""

from abc import ABC, abstractmethod
from dataclasses import dataclass
from enum import StrEnum


class Categorie(StrEnum):
    """La catégorie d'un plat de la carte."""

    ENTREE = "entrée"
    PLAT = "plat"
    DESSERT = "dessert"
    BOISSON = "boisson"


@dataclass(frozen=True)
class Plat:
    """Un plat de la carte : son nom, sa catégorie et son prix public."""

    nom: str
    categorie: Categorie
    prix: int

    def __post_init__(self) -> None:
        if self.prix <= 0:
            raise ValueError(f"Le prix de {self.nom} doit être positif.")


class Client(ABC):
    """Un client du restaurant ; chaque sorte de client a son propre tarif."""

    def __init__(self, nom: str) -> None:
        self.nom = nom

    @abstractmethod
    def calculer_prix(self, prix_public: int) -> int:
        """Renvoie le prix que paie ce client pour un plat au prix public donné."""

    def decrire(self) -> str:
        """Renvoie le nom du client suivi de sa catégorie."""
        return f"{self.nom} ({type(self).__name__})"


class Visiteur(Client):
    """Un visiteur paie le prix public."""

    def calculer_prix(self, prix_public: int) -> int:
        return prix_public


class EtudiantRestaurant(Client):
    """Un étudiant paie 60 % du prix public."""

    def calculer_prix(self, prix_public: int) -> int:
        return round(prix_public * 0.6)


class Boursier(EtudiantRestaurant):
    """Un boursier paie la moitié de ce que paie un étudiant."""

    def calculer_prix(self, prix_public: int) -> int:
        return round(super().calculer_prix(prix_public) / 2)


class DeuxiemePlatError(Exception):
    """Une commande ne peut contenir qu'un seul plat de la catégorie « plat »."""


class Commande:
    """La commande d'un client : une liste de plats."""

    def __init__(self, client: Client) -> None:
        self.client = client
        self.plats: list[Plat] = []

    def ajouter(self, plat: Plat) -> None:
        """Ajoute un plat ; lève DeuxiemePlatError pour un second plat principal."""
        if plat.categorie == Categorie.PLAT and self.compter_par_categorie().get(
            Categorie.PLAT, 0
        ):
            raise DeuxiemePlatError(
                f"{self.client.nom} a déjà un plat principal dans sa commande."
            )
        self.plats.append(plat)

    def calculer_total(self) -> int:
        """Renvoie le total de la commande, au tarif du client."""
        return sum(self.client.calculer_prix(plat.prix) for plat in self.plats)

    def compter_par_categorie(self) -> dict[Categorie, int]:
        """Renvoie le nombre de plats de chaque catégorie présente."""
        compte: dict[Categorie, int] = {}
        for plat in self.plats:
            compte[plat.categorie] = compte.get(plat.categorie, 0) + 1
        return compte

    def __len__(self) -> int:
        return len(self.plats)
