"""Tirage au sort des groupes du projet intégrateur."""

import random


def former_groupes(noms: list[str], taille: int) -> list[list[str]]:
    """Mélange les noms, sans modifier la liste reçue, et les répartit en groupes.

    Le dernier groupe peut être incomplet.
    """
    melange = random.sample(noms, len(noms))
    return [melange[debut : debut + taille] for debut in range(0, len(melange), taille)]


def equilibrer(groupes: list[list[str]]) -> list[list[str]]:
    """Si le dernier groupe n'a qu'un membre, celui-ci rejoint le groupe précédent."""
    if len(groupes) >= 2 and len(groupes[-1]) == 1:
        return groupes[:-2] + [groupes[-2] + groupes[-1]]
    return groupes
