from passlib.context import CryptContext
from jose import jwt
from datetime import datetime, timedelta

pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")

SECRET_KEY = "change-moi-en-production-avec-une-vraie-cle-secrete"
ALGORITHM = "HS256"
DUREE_TOKEN_MINUTES = 30


def hacher_mot_de_passe(mot_de_passe: str) -> str:
    return pwd_context.hash(mot_de_passe)


def verifier_mot_de_passe(mot_de_passe: str, mot_de_passe_hache: str) -> bool:
    return pwd_context.verify(mot_de_passe, mot_de_passe_hache)


def creer_token(email: str) -> str:
    expiration = datetime.utcnow() + timedelta(minutes=DUREE_TOKEN_MINUTES)
    donnees = {"sub": email, "exp": expiration}
    return jwt.encode(donnees, SECRET_KEY, algorithm=ALGORITHM)