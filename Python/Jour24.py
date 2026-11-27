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
        for composant in self.composants:
            composant.afficher()
            print("------------------")

    def valeur_totale(self):
        total = 0
        for composant in self.composants:
            total += composant.valeur_stock()
        return total

arduino = Composant("Arduino Uno", 2, 5000)
led = Composant("LED", 10, 100)
resistance = Composant("Résistance", 20, 50)
ultrason = Composant("Capteur ultrason", 3, 2500)
buzzer = Composant("Buzzer", 4, 500)
servo = Composant("Servo moteur", 2, 3000)

mon_stock = Stock()
mon_stock.ajouter(arduino)
mon_stock.ajouter(led)
mon_stock.ajouter(resistance)
mon_stock.ajouter(ultrason)
mon_stock.ajouter(buzzer)
mon_stock.ajouter(servo)

print("===== GESTION DU STOCK =====")
mon_stock.afficher_stock()
print("Valeur totale du stock :", mon_stock.valeur_totale(), "FCFA")
def rechercher(self, nom):
    for composant in self.composants:
        if composant.nom.lower() == nom.lower():
            return composant
    return None

print("\n===== RECHERCHE D'UN COMPOSANT =====")
nom = input("Nom du composant à rechercher : ")
resultat = mon_stock.rechercher(nom)

if resultat:
    print("Composant trouvé :")
    resultat.afficher()
else:
    print("Composant introuvable.")
class Stock:
    def __init__(self):
        self.composants = []

    def ajouter(self, composant):
        self.composants.append(composant)

    def afficher_stock(self):
        for composant in self.composants:
            composant.afficher()
            print("------------------")

    def rechercher(self, nom):
        for composant in self.composants:
            if composant.nom.lower() == nom.lower():
                return composant
        return None

    def valeur_totale(self):
        total = 0
        for composant in self.composants:
            total += composant.valeur_stock()
        return total
