class Utilisateur:
    def __init__(self,id_utilisateur,livres_empruntes,nom, prenom, email):
        self.id_utilisateur = id_utilisateur
        self.livres_empruntes = livres_empruntes
        self.nom = nom
        self.prenom = prenom
        self.email = email
        self.empruntes = []

    def afficher_informations(self):
        return f"ID: {self.id_utilisateur}, Nom: {self.nom}, Prénom: {self.prenom}, Email: {self.email}"
    