from donnees_csv import creation_dictionnaire


def afficher_performances(portfolio):
  print("\n--- Performances du portfolio ---")

  if not portfolio:
    print("Le portfolio est vide.")
    return

  prix_actuels = creation_dictionnaire()
  gain_perte_total = 0.0

  for symbole, infos in portfolio.items():
    quantite = infos["quantite"]
    prix_achat = infos["prix_achat"]

    if symbole not in prix_actuels:
      print(
          f"{symbole} | Quantité: {quantite} | Achat: {prix_achat:.2f} | Prix"
          " actuel absent du CSV"
      )
    else:
      prix_actuel = prix_actuels[symbole]
      gain_perte = (prix_actuel - prix_achat) * quantite
      gain_perte_total += gain_perte

      print(
          f"{symbole} | Quantité: {quantite} | Achat: {prix_achat:.2f} | Actuel:"
          f" {prix_actuel:.2f} | Gain/Perte: {gain_perte:.2f}"
      )

  print(f"\nGain/perte total : {gain_perte_total:.2f}")