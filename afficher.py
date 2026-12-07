def afficher_portfolio(portfolio):
    print("-----------Afficher portfolio ---------------")
    if not portfolio:
        print("Le portfolio est vide")
        return
    print(f"{'Symbole':<16}{'Nombre d\'actions':<28}{'Prix d\'achat':<15}")
    print("-" * 59)
    for symbole in portfolio :
            print(f"{symbole:<16}{portfolio[symbole]["quantite"]:<28}{portfolio[symbole]["prix_achat"]:<15.2f}")