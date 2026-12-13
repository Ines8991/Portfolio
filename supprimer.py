#Fonction qui permet de supprimer une action du portfolio de l'utilisateur.
#Elle demande à l'utilisateur le symbole de l'action à supprimer, puis elle met à jour le portfolio en conséquence.
from donnees_csv import creation_dictionnaire
from donnees_csv import symbole_existe_dans_csv

def supprimer_action(portfolio):
    print("------------Supprimer une action--------------")
  
    symbole = input("Entrez le symbole de l'action à supprimer : ").strip().upper()
    if symbole in portfolio : 
        del portfolio[symbole]
        print(f"L'action {symbole} a bien été supprimée du portfolio.")
    else :
        print("L'action n'est pas dans le portfolio")
