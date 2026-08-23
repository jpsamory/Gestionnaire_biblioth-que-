class GestionFichier:

    def __enter__(self):
        print("Ouverture du fichier")

    def __exit__(self, exc_type, exc_value, traceback):
        print("Fermeture du fichier")
