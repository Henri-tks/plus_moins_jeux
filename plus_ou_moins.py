import random

# Jeu "Plus ou Moins" très simple et commenté.
# Règles :
# - La borne supérieure change aléatoirement entre 20 et 100 chaque partie.
# - Le joueur choisit le mode : 10 essais ou illimité.
# - Si mode 10 essais : gain = 1€ par essai restant lorsque le nombre est trouvé.

def jeu_plus_ou_moins():
	"""Fonction principale du jeu.
    Implémente le jeu "Plus ou Moins" avec choix de mode et gestion des essais.
	"""
	print("=== Jeu Plus ou Moins ===")

	# Choix du nombre de parties (1 à 10)
	while True:
		try:
			nb_parties = int(input("Combien de parties voulez-vous jouer ? (1-10) : ").strip())
			if 1 <= nb_parties <= 10:
				break
		except ValueError:
			pass
		print("Veuillez entrer un entier entre 1 et 10.")

	# Solde initial fixe
	solde = 50.0
	print(f"Solde initial fixé à {solde:.2f}€")

	partie_courante = 0

	# Boucle sur les parties demandées
	while partie_courante < nb_parties:
		partie_courante += 1
		print(f"\n--- Partie {partie_courante} / {nb_parties} ---")
#Si c'est la 3ème partie sur 10 demandées, la console affichera : --- Partie 3 / 10 ---.
		# Vérifie le solde avant de commencer la partie
		if solde <= 0:
			print("Votre solde est à 0 €. Vous ne pouvez plus jouer. Fin du jeu.")
			break

		# Choix d'une borne supérieure aléatoire (variable chaque partie)
		borne_max = random.randint(10, 1000) #On définit dynamiquement la difficulté.
		secret = random.randint(1, borne_max) #Génération du nombre à deviner.
		print(f"Jeu entre 1 et {borne_max} (le nombre change à chaque partie).")

		# Demande du mode : 1 = 10 essais, 2 = illimité
		while True:
			choix = input("Mode ? 1 = 10 essais, 2 = illimité (tapez 1 ou 2) : ").strip()
			if choix in ('1', '2'):
				break
			print("Veuillez taper 1 ou 2.")

		max_essais = 10 if choix == '1' else None
		essais = 0

		# Si mode 1 : demande de mise
		mise = 0
		if choix == '1':
			while True:
				try:
					mise = float(input(f"Entrez votre mise pour cette partie (1-{int(solde)}) en euros : ").strip()) #Saisie du montant.
					if 1 <= mise <= solde: #Vérification cruciale pour empêcher le joueur de miser ce qu'il n'a pas.
						break
				except ValueError:
					pass
				print(f"Mise invalide. Entrez un montant entre 1 et {int(solde)}.")
			# On retire la mise du solde (mise engagée)
			solde -= mise #On retire l'argent immédiatement. Si le joueur perd ou abandonne, l'argent est déjà débité.
			print(f"Mise de {mise:.2f}€ engagée. Solde restant : {solde:.2f}€")

		# Boucle principale de la partie
		while True:
			# Si mode limité et plus d'essais, fin de partie
			if max_essais is not None and essais >= max_essais: #Condition d'échec automatique.
				print("Plus d'essais. Vous avez perdu. Le nombre était", secret)
				# perte de la mise déjà retirée
				break

			# Affiche le nombre d'essais restants (ou infini)
			reste_essais = '∞' if max_essais is None else str(max_essais - essais)
			rep = input(f"Entrez un nombre (reste {reste_essais} essais) ou 'q' pour quitter : ")

			# Option quitter
			if rep.strip().lower() == 'q':
				print("Abandon. Le nombre était", secret)
				# abandon = perte de la mise
				# Si souhaite quitter totalement, on arrête tout
				print("Fin du jeu demandée par le joueur.")
				partie_courante = nb_parties  # force fin des parties
				break

			# Vérification que l'entrée est un entier
			try:
				guess = int(rep)
			except ValueError:
				print("Entrée invalide. Entrez un nombre entier ou 'q'.")
				continue

			essais += 1

			# Indication plus/moins
			if guess < secret:
				print("Plus")
			elif guess > secret:
				print("Moins")
			else:
				# Calcul du nombre d'essais restants
				remaining = 0 if max_essais is None else (max_essais - essais)
				# Si mode 1 et mise engagée, rémunération = mise * 0.1 par essai restant
				if choix == '1':
					per_unit = mise * 0.1
					gain = round(per_unit * remaining, 2)
					# remboursement de la mise + gain
					solde += mise + gain
					print(f"Bravo ! Trouvé en {essais} essais. Vous récupérez {mise:.2f}€ et gagnez {gain:.2f}€. Solde : {solde:.2f}€")
				else:
					# comportement antérieur pour les autres modes : 1€ par essai restant
					if max_essais is None:
						gain = 0
					else:
						gain = remaining
					print(f"Bravo ! Trouvé en {essais} essais. Vous gagnez {gain}€.")
				break

		# Après la partie, afficher solde
		print(f"Solde après la partie : {solde}€")

		# Si solde est à 0, fin du jeu
		if solde <= 0:
			print("Votre solde est à 0 €. Vous ne pouvez plus jouer. Fin du jeu.")
			break


if __name__ == '__main__':
	jeu_plus_ou_moins()