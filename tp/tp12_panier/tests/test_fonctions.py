"""Tests des fonctions de calcul de la remise et des frais."""

import pytest

from tp12_panier.panier import calculer_frais, calculer_taux_remise


@pytest.mark.parametrize(
    ("montant", "attendu"),
    [
        (0, 0.0),
        (19_999, 0.0),
        (20_000, 0.05),
        (20_001, 0.05),
        (49_999, 0.05),
        (50_000, 0.10),
        (50_001, 0.10),
    ],
)
def test_le_taux_de_remise_respecte_les_seuils_inclus(
    montant: int, attendu: float
) -> None:
    taux = calculer_taux_remise(montant)

    assert taux == attendu


@pytest.mark.parametrize(
    ("montant", "mode", "attendu"),
    [
        (12_345, "E", 0),
        (12_345, "e", 0),
        (12_345, "M", 123),
        (12_345, "m", 123),
    ],
)
def test_les_frais_dependent_du_mode_de_paiement(
    montant: int, mode: str, attendu: int
) -> None:
    frais = calculer_frais(montant, mode)

    assert frais == attendu


def test_un_mode_inconnu_leve_value_error_avec_son_nom() -> None:
    mode = "C"

    with pytest.raises(ValueError, match="C"):
        calculer_frais(1000, mode)
