import time
from fastapi.testclient import TestClient
from api import app

client = TestClient(app)

def test_accueil():
    response = client.get("/")
    assert response.status_code == 200
    assert response.json() == {"message": "Bienvenue sur l'API Bibliothèque"}

def test_lister_livres():
    response = client.get("/livres")
    assert response.status_code == 200
    assert isinstance(response.json(), list)

def test_creer_livre():
    nouveau_livre = {
        "titre": "Test Livre",
        "auteur": "Auteur Test",
        "annee_publication": 2024
    }
    response = client.post("/livres", json=nouveau_livre)
    assert response.status_code == 200
    data = response.json()
    assert data["titre"] == nouveau_livre["titre"]
    assert data["auteur"] == nouveau_livre["auteur"]
    assert data["annee_publication"] == nouveau_livre["annee_publication"]
    assert data["disponible"] is True

def test_creer_livre_invalide():
    
    livre_invalide = {
        "titre": "Livre Invalide"
        
    }
    response = client.post("/livres", json=livre_invalide)
    assert response.status_code == 422 

def test_emprunter_livre():
    
    nouveau_livre = {
        "titre": "Livre Test Emprunt",
        "auteur": "Auteur Test",
        "annee_publication": 2021
    }
    reponse_livre = client.post("/livres", json=nouveau_livre)
    id_livre = reponse_livre.json()["id"]

    email_unique = f"test.user.{int(time.time())}@mail.com"
    nouvel_utilisateur = {
        "nom": "Nom Test",  
        "prenom": "Prenom Test",
        "email": "test.user@mail.com"
    }
    reponse_utilisateur = client.post("/utilisateurs", json=nouvel_utilisateur)
    id_utilisateur = reponse_utilisateur.json()["id"]

    emprunter = {
        "id_utilisateur": id_utilisateur,
        "id_livre": id_livre
    }
    response = client.post("/emprunts", json=emprunter)
    assert response.status_code == 200
    assert "emprunté" in response.json()["message"]
    

    reponse_livres = client.get("/livres")
    livres = reponse_livres.json()
    livre_emprunte = next(l for l in livres if l["id"] == id_livre)
    assert livre_emprunte["disponible"] is False
