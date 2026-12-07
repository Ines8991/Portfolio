from donnees_csv import creation_dictionnaire
from donnees_csv import symbole_existe_dans_csv

def supprimer_action(portfolio):
    print("------------Supprimer une action--------------")
   # symbole = input("Entrez le symbole de l'action : ").strip().upper()
    #while not symbole_existe_dans_csv(symbole):
     #   symbole = input("Symbole invalide, veuillez entrer un symbole valide : ").strip().upper()
    prix_actuels = creation_dictionnaire() 
    symbole = symbole_existe_dans_csv(prix_actuels)
    if symbole in portfolio : 
        del portfolio[symbole]
        print(f"L'action {symbole} a bien été supprimée du portfolio.")
    else :
        print("L'action n'est pas dans le portfolio")
