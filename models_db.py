from datetime import date
from sqlalchemy.orm import declarative_base, sessionmaker
from sqlalchemy import Column, Date, ForeignKey, Integer, String, Boolean, create_engine
from auth import hacher_mot_de_passe

Base = declarative_base()

class LivreDB(Base):
    __tablename__ = "livre_orm"

    id_livre = Column(Integer, primary_key=True, autoincrement=True)
    titre = Column(String, nullable=False)
    auteur = Column(String, nullable=False)
    annee_publication = Column(Integer)
    disponible = Column(Boolean, default=True)


class UtilisateurDB(Base):
    __tablename__ = "utilisateur_orm"

    id_utilisateur = Column(Integer, primary_key=True, autoincrement=True)
    nom = Column(String, nullable=False)
    prenom = Column(String, nullable=False)
    email = Column(String, nullable=False, unique=True)
    mot_de_passe_hache = Column(String, nullable=False)


class EmpruntDB(Base):
    __tablename__ = "emprunt_orm"

    id_emprunt = Column(Integer, primary_key=True, autoincrement=True)
    id_utilisateur = Column(Integer, ForeignKey("utilisateur_orm.id_utilisateur"))
    id_livre = Column(Integer, ForeignKey("livre_orm.id_livre"))
    date_emprunt = Column(Date)
    date_retour = Column(Date, nullable=True)


engine = create_engine("sqlite:///bibliotheque_orm.db")
Base.metadata.create_all(engine)

Session = sessionmaker(bind=engine)


if __name__ == "__main__":
    session = Session()

    livre1 = LivreDB(titre="1984", auteur="George Orwell", annee_publication=1949)

    user1 = UtilisateurDB(
        nom="Diop",
        prenom="Prince",
        email="prince@mail.com",
        mot_de_passe_hache=hacher_mot_de_passe("motdepasse123")
    )

    session.add(livre1)
    session.add(user1)
    session.commit()

    emprunt1 = EmpruntDB(
        id_utilisateur=user1.id_utilisateur,
        id_livre=livre1.id_livre,
        date_emprunt=date.today()
    )
    livre1.disponible = False

    session.add(emprunt1)
    session.commit()

    livres = session.query(LivreDB).all()
    for l in livres:
        print(l.titre, "-", "disponible" if l.disponible else "emprunté")

    session.close()