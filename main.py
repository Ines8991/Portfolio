import json
import os

from donnees_csv import symbole_existe_dans_csv
from supprimer import supprimer_action
from afficher import afficher_portfolio
from ajouter import ajouter_action 
from performances import afficher_performances

def charger_portfolio():
  if os.path.exists("portfolio.json"):  #Verifie si portfolio existe sinon renvoie vide
    with open("portfolio.json", "r", encoding="utf-8") as fichier:  # désérialise le fichier json en un dictionnaire Python
      return json.load(fichier)
  else:
    return {}


def sauvegarder_portfolio(portfolio):
  with open("portfolio.json", "w", encoding="utf-8") as fichier: #sérialise le dictionnaire python en un fichier json
    json.dump(portfolio, fichier, indent=4)

def main():
    portfolio = charger_portfolio() #Chargement du portfolio depuis le fichier JSON

    while True:
        afficher_menu()
        choix_saisi = input("Entrez votre choix ").strip()

        if choix_saisi.isdigit(): #On verifie si l'utilisateur a entré un entier sinon le programme plante
            choix = int(choix_saisi)
        else:
            choix = -1

        match choix : 
            case 1 : 
                ajouter_action(portfolio)
                sauvegarder_portfolio(portfolio)  # Sauvegarde du portfolio après l'ajout d'une action
            case 2 : 
                supprimer_action(portfolio)
                sauvegarder_portfolio(portfolio)  # Sauvegarde du portfolio après la suppression d'une action
            case 3 : 
                  afficher_portfolio(portfolio)
            case 4 : 
                afficher_performances(portfolio)
            case 5 : 
                  sauvegarder_portfolio(portfolio)
                  print("5. Portfolio sauvegardé. Continuez à investir intelligemment! A bientot!")
                  break
            case _ : 
                print("Votre choix invalide. Veuillez entrer un nombre entre 1 et 5.")
                
            



def afficher_menu():
    print("----------------------- Gestion de Portfolio----------------------------")
    print("1. Ajouter une action")
    print("2. Supprimer une action")
    print("3. Afficher le portfolio")
    print("4. Afficher les performances")
    print("5. Quitter")

main()
