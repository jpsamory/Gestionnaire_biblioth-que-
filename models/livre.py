class Livre:
    def __init__(self, titre, auteur, annee_publication):
        self.titre = titre
        self.auteur = auteur
        self.annee_publication = annee_publication
        self.disponible = True 

    def afficher_informations(self):
        return f"Titre: {self.titre}, Auteur: {self.auteur}, Année de publication: {self.annee_publication}, Disponible: {'Oui' if self.disponible else 'Non'}"

class LivreNumerique(Livre):
    def __init__(self, titre, auteur, annee_publication, format_fichier):
        super().__init__(titre, auteur, annee_publication)
        self.format_fichier = format_fichier

    def afficher_informations(self):
        return f"Titre: {self.titre}, Auteur: {self.auteur}, Année de publication: {self.annee_publication}, Format du fichier: {self.format_fichier}, Disponible: {'Oui' if self.disponible else 'Non'}"

class LivreImprime(Livre):
    def __init__(self, titre, auteur, annee_publication, nombre_pages):
        super().__init__(titre, auteur, annee_publication)
        self.nombre_pages = nombre_pages

    def afficher_informations(self):
        return f"Titre: {self.titre}, Auteur: {self.auteur}, Année de publication: {self.annee_publication}, Nombre de pages: {self.nombre_pages}, Disponible: {'Oui' if self.disponible else 'Non'}"

import json

def sauvegarder_catalogue(livres):
    data = []

    for livre in livres:
        data.append({
            "titre": livre.titre,
            "auteur": livre.auteur,
            "annee_publication": livre.annee_publication,
            "disponible": livre.disponible
        })

    with open("data/catalogue.json", "w", encoding="utf-8") as fichier:
        json.dump(data, fichier, indent=4, ensure_ascii=False)


def charger_catalogue():
    with open("data/catalogue.json", "r", encoding="utf-8") as fichier:
        data = json.load(fichier)

    return data