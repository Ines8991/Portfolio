#Ce fichier contient la fonction afficher_portfolio qui affiche le contenu du portfolio de l'utilisateur.

def afficher_portfolio(portfolio):
    print("-----------Mon portfolio ---------------")
    if not portfolio:
        print("Le portfolio est vide")
        return
    print(f"{'Symbole':<16}|{'Nombre d\'actions':<28}|{'Prix d\'achat':<15}") #<16 aligne le texte à gauche sur 16 caractères pour la premiere colonne et ainsi de suite
    print("-" * 59)
    for symbole in portfolio :
            print(f"{symbole:<16}|{portfolio[symbole]["quantite"]:<28}|{portfolio[symbole]["prix_achat"]:<15.2f}")