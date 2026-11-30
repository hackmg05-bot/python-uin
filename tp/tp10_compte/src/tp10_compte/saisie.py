"""Saisies au clavier, contrôlées."""


def saisir_montant(message: str) -> int:
    """Demande un entier et le redemande tant que la saisie n'en est pas un."""
    while True:
        saisie = input(message).strip()
        try:
            return int(saisie)
        except ValueError:
            print(f"« {saisie} » n'est pas un nombre entier. Recommencez.")
