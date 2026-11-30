"""Tests du panier d'achats."""

import pytest

from tp12_panier.panier import ArticleAbsentError, Panier, QuantiteInvalideError


@pytest.fixture
def panier() -> Panier:
    """Un panier contenant 3 kg de riz à 600 FCFA et 2 kg de sucre à 850 FCFA."""
    panier = Panier()
    panier.ajouter("riz", 600, 3)
    panier.ajouter("sucre", 850, 2)
    return panier


def test_ajouter_un_article_nouveau(panier: Panier) -> None:
    panier.ajouter("huile", 1500)

    assert len(panier) == 3
    assert panier.quantite("huile") == 1


def test_ajouter_un_article_deja_present_cumule_les_quantites(panier: Panier) -> None:
    panier.ajouter("riz", 600, 2)

    assert len(panier) == 2
    assert panier.quantite("riz") == 5


@pytest.mark.parametrize(("prix", "quantite"), [(0, 1), (-600, 1), (600, 0), (600, -2)])
def test_ajouter_avec_un_prix_ou_une_quantite_incorrects_est_refuse(
    panier: Panier, prix: int, quantite: int
) -> None:
    with pytest.raises(QuantiteInvalideError):
        panier.ajouter("lait", prix, quantite)

    assert len(panier) == 2


def test_retirer_une_partie_de_la_quantite(panier: Panier) -> None:
    panier.retirer("riz", 2)

    assert panier.quantite("riz") == 1
    assert len(panier) == 2


def test_retirer_toute_la_quantite_fait_disparaitre_l_article(panier: Panier) -> None:
    panier.retirer("sucre", 2)

    assert panier.quantite("sucre") == 0
    assert len(panier) == 1


def test_retirer_un_article_absent_est_refuse_sans_changer_le_panier(
    panier: Panier,
) -> None:
    with pytest.raises(ArticleAbsentError):
        panier.retirer("lait")

    assert len(panier) == 2
    assert panier.calculer_total() == 3500


def test_retirer_trop_d_articles_est_refuse_sans_changer_le_panier(
    panier: Panier,
) -> None:
    with pytest.raises(QuantiteInvalideError):
        panier.retirer("sucre", 5)

    assert panier.quantite("sucre") == 2
    assert panier.calculer_total() == 3500


def test_le_total_d_un_panier_vide_est_nul() -> None:
    panier = Panier()

    assert panier.calculer_total() == 0
    assert panier.calculer_net() == 0


def test_le_total_additionne_les_lignes(panier: Panier) -> None:
    total = panier.calculer_total()

    assert total == 3 * 600 + 2 * 850


def test_le_net_deduit_la_remise_au_seuil_de_50000(panier: Panier) -> None:
    vide = Panier()
    vide.ajouter("sac de riz", 25_000, 2)

    net = vide.calculer_net()

    assert net == 45_000
