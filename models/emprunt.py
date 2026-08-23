from models.livre import Livre
from models.utilisateur import Utilisateur
from exceptions import LivreIndisponibleException
from datetime import date

class Emprunt:
    def __init__(self, ID, utilisateur, livre, date_emprunt, date_retour):
        self.ID = ID
        self.utilisateur = utilisateur
        self.livre = livre
        self.date_emprunt = date_emprunt
        self.date_retour = date_retour

    def afficher_informations(self):
        return f"ID: {self.ID}, Utilisateur: {self.utilisateur.nom} {self.utilisateur.prenom}, Livre: {self.livre.titre}, Date d'emprunt: {self.date_emprunt}, Date de retour: {self.date_retour}"

_compteur_emprunt = 0

def emprunter(livre, utilisateur):
    global _compteur_emprunt

    if not livre.disponible:
        raise LivreIndisponibleException(f"Le livre '{livre.titre}' n'est pas disponible.")

    livre.disponible = False
    utilisateur.livres_empruntes.append(livre)

    _compteur_emprunt += 1
    nouvel_emprunt = Emprunt(
        ID=_compteur_emprunt,
        utilisateur=utilisateur,
        livre=livre,
        date_emprunt=date.today(),
        date_retour=None
    )
    return nouvel_emprunt


def retourner(livre, utilisateur):
    livre.disponible = True
    if livre in utilisateur.livres_empruntes:
        utilisateur.livres_empruntes.remove(livre)

