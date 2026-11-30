"""Programme principal : groupes de projet et calendrier des jalons."""

import sys
from datetime import date

from tp07_groupes.calendrier import dates_des_jalons, jours_restants
from tp07_groupes.tirage import equilibrer, former_groupes

ETUDIANTS = [
    "Adam Moussa Salima",
    "Issoufou Mamane Falmata",
    "Mahamadou Bizo Hassana",
    "Moctar Saley Maïchatou",
    "Moussa Daouda Chamsiya",
    "Zakara Karidio Roukayatou",
    "Abdou Issakou Mohamed",
    "Amadou Bouzou Laminou",
    "Midou Hima Moustapha",
    "Oumarou Ali Aboubakr",
    "Zakou Mounkaïla Khaled",
    "Djibril Tegama Mohamed",
    "Abarchi Salifou Ousmane",
    "Mourtala Agali Abdoulaye",
]
TAILLE_PAR_DEFAUT = 3
LANCEMENT = date(2026, 12, 7)
JOURS = ["lundi", "mardi", "mercredi", "jeudi", "vendredi", "samedi", "dimanche"]


def lire_taille() -> int:
    """Renvoie la taille des groupes donnée en argument, ou la taille par défaut."""
    if len(sys.argv) > 1:
        return int(sys.argv[1])
    return TAILLE_PAR_DEFAUT


def main() -> None:
    """Forme les groupes, puis affiche le calendrier des jalons."""
    groupes = equilibrer(former_groupes(ETUDIANTS, lire_taille()))
    for numero, groupe in enumerate(groupes, start=1):
        print(f"Groupe {numero} : {', '.join(groupe)}")

    print()
    aujourdhui = date.today()
    for nom, jour in dates_des_jalons(LANCEMENT).items():
        restants = jours_restants(jour, aujourdhui)
        print(
            f"{nom:<12}{JOURS[jour.weekday()]:<10}{jour:%d/%m/%Y}  "
            f"(dans {restants} jours)"
        )


if __name__ == "__main__":
    main()
