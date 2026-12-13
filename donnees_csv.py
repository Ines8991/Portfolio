#Avec cette fonction, on peut créer un dictionnaire à partir d'un fichier CSV contenant les symboles et les prix des actions. Le dictionnaire résultant aura les symboles comme clés et les prix comme valeurs. 
#On peut également vérifier si un symbole existe dans le dictionnaire créé à partir du CSV.

import pandas as pd


def creation_dictionnaire(fichier_csv="symboles_prix.csv"):
    df = pd.read_csv(fichier_csv)
    prix_actuels = {}

    for _, ligne in df.iterrows():
        symbole = str(ligne["symbole"]).strip().upper()
        prix = float(ligne["prix"])
        if symbole:
            prix_actuels[symbole] = prix

    return prix_actuels

#Fonction qui vérifie si un symbole existe dans le dictionnaire créé à partir du CSV.
def symbole_existe_dans_csv(prix_actuels):
    symbole = input("Entrez le symbole de l'action: ").strip().upper()
    while symbole not in prix_actuels:
        symbole = (
            input("Symbole invalide, veuillez entrer un symbole valide: ")
            .strip()
            .upper()
        )
    return symbole
