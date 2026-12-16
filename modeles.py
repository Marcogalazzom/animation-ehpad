class Enfant:
    def __init__(self, prenom, age, allergies, autorisation_sortie):
        self.prenom = prenom
        self.age = age
        self.allergies = [aliment.strip().lower() for aliment in allergies]
        self.autorisation_sortie = autorisation_sortie

    def est_allergique(self, aliment):
        return aliment.strip().lower() in self.allergies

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
