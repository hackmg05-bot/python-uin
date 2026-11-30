"""Test de la fonction de la question 7 : le pourcentage de mesures dégradées."""

import pandas as pd

from analyse import pourcentage_degrade


def test_le_pourcentage_de_mesures_degradees_est_calcule_par_operateur() -> None:
    mesures = pd.DataFrame(
        {
            "operateur": ["SahelTel", "SahelTel", "NigerNet", "NigerNet", "NigerNet"],
            "debit": [1.5, 8.0, 1.0, 1.9, 2.0],
        }
    )

    resultat = pourcentage_degrade(mesures)

    assert resultat["SahelTel"] == 50.0
    assert resultat["NigerNet"] == 66.7
