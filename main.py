import os
import sqlite3

if os.path.exists("bibliotheque.db"):
    os.remove("bibliotheque.db")

from database import creer_tables, inserer_livre, recuperer_livres, inserer_utilisateur, enregistrer_emprunt, marquer_livre_emprunte

creer_tables()

livres = [
    ("Le Petit Prince", "Antoine de Saint-Exupéry", 1943),
    ("1984", "George Orwell", 1949),
]

for titre, auteur, annee_publication in livres:
    inserer_livre(titre, auteur, annee_publication)

inserer_utilisateur("Diop", "Prince", "prince@mail.com")

print("Avant emprunt :", recuperer_livres())

enregistrer_emprunt(1, 1, "2026-08-22")
marquer_livre_emprunte(1)

print("Après emprunt :", recuperer_livres())

def recuperer_livres():
    connexion = sqlite3.connect("bibliotheque.db")
    curseur = connexion.cursor()

    curseur.execute("""
        SELECT titre, auteur, annee_publication, disponible
        FROM livre
    """)

    livres = curseur.fetchall()

    connexion.close()

    return livres