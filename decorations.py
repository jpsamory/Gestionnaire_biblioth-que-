def avec_log(fonction):

    def nouvelle_fonction(*args, **kwargs):
        
        print("Avant")
        resultat = fonction(*args, **kwargs)
        print("Après")

        return resultat

    return nouvelle_fonction

@avec_log
def emprunter():
    print("Livre emprunté")

emprunter()