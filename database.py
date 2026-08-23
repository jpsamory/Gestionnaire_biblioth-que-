import sqlite3


def creer_tables():
    connexion = sqlite3.connect("bibliotheque.db")
    curseur = connexion.cursor()

    curseur.execute("""
        CREATE TABLE IF NOT EXISTS livre (
            id_livre INTEGER PRIMARY KEY AUTOINCREMENT,
            titre TEXT NOT NULL,
            auteur TEXT NOT NULL,
            annee_publication INTEGER,
            disponible BOOLEAN DEFAULT 1
        )
    """)

    curseur.execute("""
        CREATE TABLE IF NOT EXISTS utilisateur (
            id_utilisateur INTEGER PRIMARY KEY AUTOINCREMENT,
            nom TEXT NOT NULL,
            prenom TEXT NOT NULL,
            email TEXT NOT NULL UNIQUE
        )
    """)

    curseur.execute("""
        CREATE TABLE IF NOT EXISTS emprunt (
            id_emprunt INTEGER PRIMARY KEY AUTOINCREMENT,
            id_utilisateur INTEGER NOT NULL,
            id_livre INTEGER NOT NULL,
            date_emprunt DATE NOT NULL,
            date_retour DATE,
            FOREIGN KEY (id_utilisateur) REFERENCES utilisateur(id_utilisateur),
            FOREIGN KEY (id_livre) REFERENCES livre(id_livre)
        )
    """)

    connexion.commit()
    connexion.close()


def inserer_livre(titre, auteur, annee_publication):
    connexion = sqlite3.connect("bibliotheque.db")
    curseur = connexion.cursor()

    curseur.execute("""
        INSERT INTO livre (titre, auteur, annee_publication)
        VALUES (?, ?, ?)
    """, (titre, auteur, annee_publication))

    connexion.commit()
    connexion.close()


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

def inserer_utilisateur(nom, prenom, email):
    connexion = sqlite3.connect("bibliotheque.db")
    curseur = connexion.cursor()

    curseur.execute("""
        INSERT INTO utilisateur (nom, prenom, email)
        VALUES (?, ?, ?)
    """, (nom, prenom, email))

    connexion.commit()
    connexion.close()

def enregistrer_emprunt(id_utilisateur, id_livre, date_emprunt):
    connexion = sqlite3.connect("bibliotheque.db")
    curseur = connexion.cursor()

    curseur.execute("""
        INSERT INTO emprunt (id_utilisateur, id_livre, date_emprunt)
        VALUES (?, ?, ?)
    """, (id_utilisateur, id_livre, date_emprunt))

    connexion.commit()
    connexion.close()

def marquer_livre_emprunte(id_livre):
    connexion = sqlite3.connect("bibliotheque.db")
    curseur = connexion.cursor()

    curseur.execute("""
        UPDATE livre SET disponible = 0 WHERE id_livre = ?
    """, (id_livre,))

    connexion.commit()
    connexion.close()

