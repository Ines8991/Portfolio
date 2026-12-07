from donnees_csv import creation_dictionnaire
def afficher_performances(portfolio):
  print("\n--- Performances du portfolio ---")

  if not portfolio:
    print("Le portfolio est vide.")
    return

  # 1. Lecture des prix actuels depuis le CSV
  #prix_actuels = {}
  #with open("symboles_prix.csv", mode="r", encoding="utf-8") as fichier:
    #fichier.readline()  # ignore l'en-tête
    #for ligne in fichier:
      #ligne = ligne.strip()
      #if ligne != "":
       # parties = ligne.split(",")
        #symbole_csv = parties[0].strip().upper()
        #prix_csv = float(parties[1].strip())
        #prix_actuels[symbole_csv] = prix_csv

  # 2. Calculons et affichons le gain ou la perte
  prix_actuels = creation_dictionnaire()
  gain_perte_total = 0.0

  for symbole, infos in portfolio.items():
    quantite = infos["quantite"]
    prix_achat = infos["prix_achat"]
    prix_actuel = prix_actuels[symbole]

    gain_perte = (prix_actuel - prix_achat) * quantite
    gain_perte_total = gain_perte_total + gain_perte
    print(
        f"{symbole} | Quantité: {quantite} | Achat: {prix_achat:.2f} | Actuel:"
        f" {prix_actuel:.2f} | Gain/Perte: {gain_perte:.2f}"
    )

  print(f"\nGain/perte total : {gain_perte_total:.2f}")