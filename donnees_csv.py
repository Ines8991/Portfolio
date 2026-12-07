#import csv


#def symbole_existe_dans_csv(symbole, fichier_csv="symboles_prix.csv"):
#    symbole = symbole.strip().upper()
 #   with open(fichier_csv, mode="r", encoding="utf-8", newline="") as f:
  #      lecteur = csv.DictReader(f)
   #     for ligne in lecteur:
    #        if ligne["symbole"].strip().upper() == symbole:
     #           return True
    #return False
#Création du dictionnaire des symboles et prix à partir du fichier csv
def creation_dictionnaire():
    prix_actuels = {}
    with open("symboles_prix.csv", mode="r", encoding="utf-8") as fichier:
        fichier.readline()  # ignore l'en-tête du fichier csv
        for ligne in fichier:
            ligne = ligne.strip()
            if ligne != "":
                parties = ligne.split(",")
                symbole_csv = parties[0].strip().upper()
                prix_csv = float(parties[1].strip())
                prix_actuels[symbole_csv] = prix_csv
    return prix_actuels
def symbole_existe_dans_csv(prix_actuels):

  # 1. Vérifions que le symbole existe dans le CSV des prix actuels
    symbole = input("Entrez le symbole de l'action: ").strip().upper()
    while symbole not in prix_actuels:
        symbole = (
        input("Symbole invalide, veuillez entrer un symbole valide: ")
        .strip()
        .upper()
    )
    return symbole
