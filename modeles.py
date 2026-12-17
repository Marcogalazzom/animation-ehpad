class Resident:
    def __init__(self, prenom, nom, numero_chambre):
        self.prenom = prenom
        self.nom = nom
        self.numero_chambre = numero_chambre

class Activite:
    def __init__(self, nom, liste_participants):
        self.nom = nom
        self.liste_participants = liste_participants

    def noter_present(self, resident):
        if resident not in self.liste_participants:
            self.liste_participants.append(resident)

class Animateur:
    def __init__(self, prenom, diplome):
        self.prenom = prenom
        self.diplome = diplome

    def est_diplome(self):
        return self.diplome == "BAFA"


def nombre_participations(resident, activites):
    compteur = 0
    for activite in activites:
        if resident in activite.liste_participants:
            compteur += 1
    return compteur

def residents_isoles(residents, activites):
    residents_actifs = []
    isoles = []
    for activite in activites:
        for resident in activite.liste_participants:
            if resident not in residents_actifs:
                residents_actifs.append(resident)

    for resident in residents:
        if resident not in residents_actifs:
            isoles.append(resident)

    return isoles