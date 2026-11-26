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


# Création des objets
arduino = Composant("Arduino Uno", 2, 5000)
led = Composant("LED", 10, 100)

# Affichage des informations
print("=== ARDUINO ===")
arduino.afficher()
print("Valeur du stock :", arduino.valeur_stock(), "FCFA")

print("\n=== LED ===")
led.afficher()
print("Valeur du stock :", led.valeur_stock(), "FCFA")

