
def effacer_ecran():
    print("\033[2J\033[H", end="")


class Composant:
    def __init__(self, nom, quantite, prix):
        self.nom = nom
        self.quantite = quantite
        self.prix = prix

    def afficher(self):
        print("Nom :", self.nom)
        print("Quantité :", self.quantite)
        print("Prix unitaire :", self.prix, "FCFA")

    def valeur_stock(self):
        return self.quantite * self.prix


class Stock:
    def __init__(self):
        self.composants = []

    def ajouter(self, composant):
        self.composants.append(composant)

    def afficher_stock(self):
        if not self.composants:
            print("Le stock est vide.")
            return

        print("CONTENU DU STOCK ")
        for composant in self.composants:
            composant.afficher()
            print("------------------")

    def rechercher(self, nom):
        nom = nom.strip().casefold()

        for composant in self.composants:
            if composant.nom.strip().casefold() == nom:
                return composant

        return None

    def valeur_totale(self):
        total = 0
        for composant in self.composants:
            total += composant.valeur_stock()
        return total


class Application:
    def __init__(self):
        self.nom = "Gestion de stock électronique"
        self.stock = Stock()
        self.initialiser_stock()

    def initialiser_stock(self):
        composants = [
            Composant("Arduino Uno", 2, 5000),
            Composant("LED", 10, 100),
            Composant("Résistance", 20, 50),
            Composant("Capteur ultrason", 3, 2500),
            Composant("Buzzer", 4, 500),
            Composant("Servo moteur", 2, 3000)
        ]

        for composant in composants:
            self.stock.ajouter(composant)

    def bienvenue(self):
      
        print("Bienvenue dans", self.nom)
    

    def afficher_menu(self):
        print("\n_ MENU PRINCIPAL_")
        print("1. Afficher le stock")
        print("2. Rechercher un composant")
        print("3. Ajouter un composant")
        print("4. Afficher la valeur du stock")
        print("0. Quitter")

    def demarrer(self):
        self.bienvenue()
        input("\nAppuyez sur Entrée pour commencer...")

        while True:
            effacer_ecran()
            self.afficher_menu()
            choix = input("\nVotre choix : ")

            effacer_ecran()

            if choix == "1":
                self.stock.afficher_stock()

            elif choix == "2":
                nom = input("Nom du composant à rechercher : ")
                resultat = self.stock.rechercher(nom)

                if resultat is not None:
                    print("\n_RÉSULTAT DE LA RECHERCHE_")
                    resultat.afficher()
                else:
                    print("\nComposant introuvable.")

            elif choix == "3":
                nom = input("Nom du nouveau composant : ").strip()

                if not nom:
                    print("Le nom ne peut pas être vide.")
                    input("\nAppuyez sur Entrée pour continuer...")
                    continue

                try:
                    quantite = int(input("Quantité : "))
                    prix = int(input("Prix unitaire : "))

                    if quantite < 0 or prix < 0:
                        print("La quantité et le prix doivent être positifs ou nuls.")
                    else:
                        nouveau = Composant(nom, quantite, prix)
                        self.stock.ajouter(nouveau)
                        print("\nComposant ajouté avec succès.")

                except ValueError:
                    print("\nVeuillez saisir des nombres entiers valides.")

            elif choix == "4":
                total = self.stock.valeur_totale()
                print("\nValeur totale du stock :", total, "FCFA")

            elif choix == "0":
                print("\nFermeture de l'application.")
                break

            else:
                print("\nChoix invalide. Réessayez.")

            input("\nAppuyez sur Entrée pour revenir au menu...")


app = Application()
app.demarrer()
