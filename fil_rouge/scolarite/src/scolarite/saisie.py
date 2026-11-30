"""Saisies au clavier, contrôlées."""


def saisir_reel(message: str) -> float:
    """Demande un nombre réel et le redemande tant que la saisie n'en est pas un."""
    while True:
        saisie = input(message).strip().replace(",", ".")
        try:
            return float(saisie)
        except ValueError:
            print(f"« {saisie} » n'est pas un nombre. Recommencez.")
