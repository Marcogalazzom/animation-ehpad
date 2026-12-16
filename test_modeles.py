from modeles import Animateur, Enfant, enfants_sans_autorisation


def test_enfant_allergique_au_kiwi():
    adam = Enfant("Adam", 8, ["kiwi"], False)
    assert adam.est_allergique("kiwi")

def test_enfant_sans_allergie():
    baptiste = Enfant("Baptiste", 12, [], True)
    assert not baptiste.est_allergique("arachide")

def test_enfants_sans_autorisation():
    adam = Enfant("Adam", 8, ["kiwi"], False)
    baptiste = Enfant("Baptiste", 12, [], True)
    assert enfants_sans_autorisation([adam, baptiste]) == ["Adam"]

def test_animateur_diplome():
    marco = Animateur("Marco", "BAFA")
    assert marco.est_diplome()

def test_animateur_non_diplome():
    marine = Animateur("Marine", "BAC")
    assert not marine.est_diplome()

def test_allergie_avec_majuscule():
    lina = Enfant("Lina", 7, ["kiwi"], True)
    assert lina.est_allergique("Kiwi")