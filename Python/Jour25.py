class Application:
    def __init__(self):
        self.nom = "Gestion de stock électronique"

    def bienvenue(self):
        print("=" * 40)
        print("Bienvenue dans", self.nom)
        print("=" * 40)

    def afficher_menu(self):
        print("\n===== MENU PRINCIPAL =====")
        print("1. Afficher le stock")
        print("2. Rechercher un composant")
        print("3. Ajouter un composant")
        print("4. Afficher la valeur du stock")
        print("0. Quitter")

    def demarrer(self):
        self.bienvenue()

        while True:
            self.afficher_menu()
            choix = input("\nVotre choix : ")

            if choix == "1":
                print("\nAffichage du stock")

            elif choix == "2":
                nom = input("Nom du composant à rechercher : ")
                print("Recherche de :", nom)

            elif choix == "3":
                nom = input("Nom du nouveau composant : ")
                print("Ajout de :", nom)

            elif choix == "4":
                print("\nCalcul de la valeur totale du stock")

            elif choix == "0":
                print("\nFermeture de l'application.")
                break

            else:
                print("\nChoix invalide. Réessayez.")


# Création et lancement de l'application
app = Application()
app.demarrer()