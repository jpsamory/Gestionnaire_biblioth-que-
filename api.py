from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from datetime import date
from models_db import Session, LivreDB, UtilisateurDB, EmpruntDB
from auth import hacher_mot_de_passe, verifier_mot_de_passe, creer_token

app = FastAPI()


@app.get("/")
def accueil():
    return {"message": "Bienvenue sur l'API Bibliothèque"}


class LivreCreate(BaseModel):
    titre: str
    auteur: str
    annee_publication: int


@app.get("/livres")
def lister_livres():
    session = Session()
    livres = session.query(LivreDB).all()
    resultat = [
        {
            "id": livre.id_livre,
            "titre": livre.titre,
            "auteur": livre.auteur,
            "annee_publication": livre.annee_publication,
            "disponible": livre.disponible
        }
        for livre in livres
    ]
    session.close()
    return resultat


@app.post("/livres")
def creer_livre(livre: LivreCreate):
    session = Session()
    nouveau_livre = LivreDB(
        titre=livre.titre,
        auteur=livre.auteur,
        annee_publication=livre.annee_publication
    )
    session.add(nouveau_livre)
    session.commit()
    session.refresh(nouveau_livre)
    resultat = {
        "id": nouveau_livre.id_livre,
        "titre": nouveau_livre.titre,
        "auteur": nouveau_livre.auteur,
        "annee_publication": nouveau_livre.annee_publication,
        "disponible": nouveau_livre.disponible
    }
    session.close()
    return resultat


@app.delete("/livres/{id_livre}")
def supprimer_livre(id_livre: int):
    session = Session()
    livre = session.query(LivreDB).filter(LivreDB.id_livre == id_livre).first()

    if livre is None:
        session.close()
        return {"erreur": f"Aucun livre trouvé avec l'id {id_livre}"}

    titre_livre = livre.titre
    session.delete(livre)
    session.commit()
    session.close()
    return {"message": f"Livre '{titre_livre}' supprimé avec succès"}


@app.put("/livres/{id_livre}")
def mettre_a_jour_livre(id_livre: int, livre: LivreCreate):
    session = Session()
    livre_existant = session.query(LivreDB).filter(LivreDB.id_livre == id_livre).first()

    if livre_existant is None:
        session.close()
        return {"erreur": f"Aucun livre trouvé avec l'id {id_livre}"}

    livre_existant.titre = livre.titre
    livre_existant.auteur = livre.auteur
    livre_existant.annee_publication = livre.annee_publication

    session.commit()
    session.refresh(livre_existant)
    resultat = {
        "id": livre_existant.id_livre,
        "titre": livre_existant.titre,
        "auteur": livre_existant.auteur,
        "annee_publication": livre_existant.annee_publication,
        "disponible": livre_existant.disponible
    }
    session.close()
    return resultat


class UtilisateurCreate(BaseModel):
    nom: str
    prenom: str
    email: str
    mot_de_passe: str


@app.get("/utilisateurs")
def lister_utilisateurs():
    session = Session()
    utilisateurs = session.query(UtilisateurDB).all()
    resultat = [
        {
            "id": u.id_utilisateur,
            "nom": u.nom,
            "prenom": u.prenom,
            "email": u.email
        }
        for u in utilisateurs
    ]
    session.close()
    return resultat


@app.post("/utilisateurs")
def creer_utilisateur(utilisateur: UtilisateurCreate):
    session = Session()
    nouvel_utilisateur = UtilisateurDB(
        nom=utilisateur.nom,
        prenom=utilisateur.prenom,
        email=utilisateur.email,
        mot_de_passe_hache=hacher_mot_de_passe(utilisateur.mot_de_passe)
    )
    session.add(nouvel_utilisateur)
    session.commit()
    session.refresh(nouvel_utilisateur)
    resultat = {
        "id": nouvel_utilisateur.id_utilisateur,
        "nom": nouvel_utilisateur.nom,
        "prenom": nouvel_utilisateur.prenom,
        "email": nouvel_utilisateur.email
    }
    session.close()
    return resultat


@app.delete("/utilisateurs/{id_utilisateur}")
def supprimer_utilisateur(id_utilisateur: int):
    session = Session()
    utilisateur = session.query(UtilisateurDB).filter(UtilisateurDB.id_utilisateur == id_utilisateur).first()

    if utilisateur is None:
        session.close()
        return {"erreur": f"Aucun utilisateur trouvé avec l'id {id_utilisateur}"}

    nom_complet = f"{utilisateur.nom} {utilisateur.prenom}"
    session.delete(utilisateur)
    session.commit()
    session.close()
    return {"message": f"Utilisateur '{nom_complet}' supprimé avec succès"}


@app.put("/utilisateurs/{id_utilisateur}")
def mettre_a_jour_utilisateur(id_utilisateur: int, utilisateur: UtilisateurCreate):
    session = Session()
    utilisateur_existant = session.query(UtilisateurDB).filter(UtilisateurDB.id_utilisateur == id_utilisateur).first()

    if utilisateur_existant is None:
        session.close()
        return {"erreur": f"Aucun utilisateur trouvé avec l'id {id_utilisateur}"}

    utilisateur_existant.nom = utilisateur.nom
    utilisateur_existant.prenom = utilisateur.prenom
    utilisateur_existant.email = utilisateur.email
    utilisateur_existant.mot_de_passe_hache = hacher_mot_de_passe(utilisateur.mot_de_passe)

    session.commit()
    session.refresh(utilisateur_existant)
    resultat = {
        "id": utilisateur_existant.id_utilisateur,
        "nom": utilisateur_existant.nom,
        "prenom": utilisateur_existant.prenom,
        "email": utilisateur_existant.email
    }
    session.close()
    return resultat


class LoginRequest(BaseModel):
    email: str
    mot_de_passe: str


@app.post("/login")
def login(donnees: LoginRequest):
    session = Session()
    utilisateur = session.query(UtilisateurDB).filter(UtilisateurDB.email == donnees.email).first()

    if utilisateur is None:
        session.close()
        raise HTTPException(status_code=401, detail="Email ou mot de passe incorrect")

    mot_de_passe_valide = verifier_mot_de_passe(donnees.mot_de_passe, utilisateur.mot_de_passe_hache)
    session.close()

    if not mot_de_passe_valide:
        raise HTTPException(status_code=401, detail="Email ou mot de passe incorrect")

    token = creer_token(donnees.email)
    return {"access_token": token, "token_type": "bearer"}


class EmpruntCreate(BaseModel):
    id_utilisateur: int
    id_livre: int


@app.get("/emprunts")
def lister_emprunts():
    session = Session()
    emprunts = session.query(EmpruntDB).all()
    resultat = [
        {
            "id_emprunt": e.id_emprunt,
            "id_utilisateur": e.id_utilisateur,
            "id_livre": e.id_livre,
            "date_emprunt": str(e.date_emprunt),
            "date_retour": str(e.date_retour) if e.date_retour else None
        }
        for e in emprunts
    ]
    session.close()
    return resultat


@app.post("/emprunts")
def emprunter_livre(emprunt: EmpruntCreate):
    session = Session()

    livre = session.query(LivreDB).filter(LivreDB.id_livre == emprunt.id_livre).first()

    if livre is None:
        session.close()
        return {"erreur": f"Aucun livre trouvé avec l'id {emprunt.id_livre}"}

    if not livre.disponible:
        titre_indisponible = livre.titre
        session.close()
        return {"erreur": f"Le livre '{titre_indisponible}' n'est pas disponible"}

    titre_livre = livre.titre

    nouvel_emprunt = EmpruntDB(
        id_utilisateur=emprunt.id_utilisateur,
        id_livre=emprunt.id_livre,
        date_emprunt=date.today()
    )
    livre.disponible = False

    session.add(nouvel_emprunt)
    session.commit()
    session.refresh(nouvel_emprunt)

    resultat = {
        "id_emprunt": nouvel_emprunt.id_emprunt,
        "id_utilisateur": nouvel_emprunt.id_utilisateur,
        "id_livre": nouvel_emprunt.id_livre,
        "date_emprunt": str(nouvel_emprunt.date_emprunt),
        "message": f"Livre '{titre_livre}' emprunté avec succès"
    }
    session.close()
    return resultat


@app.put("/emprunts/{id_emprunt}/retour")
def retourner_livre(id_emprunt: int):
    session = Session()

    emprunt = session.query(EmpruntDB).filter(EmpruntDB.id_emprunt == id_emprunt).first()

    if emprunt is None:
        session.close()
        return {"erreur": f"Aucun emprunt trouvé avec l'id {id_emprunt}"}

    livre = session.query(LivreDB).filter(LivreDB.id_livre == emprunt.id_livre).first()

    if livre is None:
        session.close()
        return {"erreur": f"Aucun livre trouvé avec l'id {emprunt.id_livre}"}

    titre_livre = livre.titre
    livre.disponible = True
    emprunt.date_retour = date.today()

    session.commit()
    session.refresh(emprunt)

    resultat = {
        "id_emprunt": emprunt.id_emprunt,
        "id_utilisateur": emprunt.id_utilisateur,
        "id_livre": emprunt.id_livre,
        "date_emprunt": str(emprunt.date_emprunt),
        "date_retour": str(emprunt.date_retour),
        "message": f"Livre '{titre_livre}' retourné avec succès"
    }
    session.close()
    return resultat