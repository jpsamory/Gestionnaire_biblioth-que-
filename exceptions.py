class LivreIndisponibleException(Exception):
    pass
if __name__ == "__main__":
    try:
        raise LivreIndisponibleException("Le livre est indisponible.")
    except LivreIndisponibleException as e:
        print(f"Erreur : {e}")