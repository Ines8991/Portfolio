#Fonction qui permet d'ajouter une action au portfolio de l'utilisateur. Elle demande à l'utilisateur le symbole de l'action, le nombre d'actions et le prix d'achat, puis elle met à jour le portfolio en conséquence.

from donnees_csv import creation_dictionnaire
from donnees_csv import symbole_existe_dans_csv
def ajouter_action(portfolio):
  print("\n--- Ajouter une action ---")


  prix_actuels = creation_dictionnaire()
  symbole = symbole_existe_dans_csv(prix_actuels)
  # 2. Validation du nombre d'actions qui est un entier strictement positif
  nb_actions = input("Entrez le nombre d'actions: ").strip()
  while not nb_actions.isdigit() or int(nb_actions) <= 0: #On vérifie si l'utilisateur a entré un entier strictement positif
    nb_actions = input(
        "Le nombre d'actions est invalide car non entier ou négatif, veuillez entrer un nombre valide: "
    ).strip()
  nb_actions = int(nb_actions)

  # 3. Validation du prix d'achat (nombre décimal positif, l'utilisateur peut utiliser un point ou une virgule)
  prix_achat = input("Entrez le prix d'achat: ").strip().replace(",", ".")
  while (
      not prix_achat.replace(".", "", 1).isdigit() or float(prix_achat) <= 0
  ):
    prix_achat = (
        input("Le prix d'achat est invalide, veuillez entrer un prix valide: ")
        .strip()
        .replace(",", ".")
    )

  prix_achat = float(prix_achat)

  # 4. Ajout de l'action ou mise à jour de la quantité et du prix moyen pondéré
  if symbole in portfolio:
    nb_avant = portfolio[symbole]["quantite"]
    prix_avant = portfolio[symbole]["prix_achat"]

    nouvelle_quantite = nb_avant + nb_actions
    nouveau_prix_achat = (
        (prix_avant * nb_avant) + (prix_achat * nb_actions)
    ) / nouvelle_quantite   #Calcul du prix moyen

    portfolio[symbole]["quantite"] = nouvelle_quantite
    portfolio[symbole]["prix_achat"] = nouveau_prix_achat
  else:
    portfolio[symbole] = {"quantite": nb_actions, "prix_achat": prix_achat}

  print(f"{symbole} a bien été ajouté au portfolio.")