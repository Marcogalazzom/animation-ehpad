class Enfant:
    def __init__(self, prenom, age, allergies, autorisation_sortie):
        self.prenom = prenom
        self.age = age
        self.allergies = allergies
        self.autorisation_sortie = autorisation_sortie

    def est_allergique(self, aliment):
        return aliment in self.allergies

class Animateur:
    def __init__(self, prenom, diplome):
        self.prenom = prenom
        self.diplome = diplome

    def est_diplome(self):
        return self.diplome == "BAFA"

def enfants_sans_autorisation(enfants):
    liste_enfants_sans_autorisation = []
    for enfant in enfants:
        if not enfant.autorisation_sortie:
            liste_enfants_sans_autorisation.append(enfant.prenom)

    return liste_enfants_sans_autorisation

# Enfants
adam = Enfant("Adam", 8, ["kiwi"], False)
baptiste = Enfant("Baptiste", 12, [], True)
colin = Enfant("Colin", 9, ["arachide", "pomme"], False)

# Tests des méthodes pour les enfants
print(adam.est_allergique("kiwi"))
print(baptiste.est_allergique("arachide"))

print(enfants_sans_autorisation([adam, baptiste, colin]))

# Animateurs
marco = Animateur("Marco", "BAFA")
marine = Animateur("Marine", "BAC")

# Tests des méthodes pour les animateurs
print(marco.est_diplome())
print(marine.est_diplome())