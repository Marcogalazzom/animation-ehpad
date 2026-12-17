from modeles import Activite, Resident, nombre_participations, residents_isoles


def test_resident_present():
    rene = Resident("René", "Descartes", 302)
    scrabble = Activite("Scrabble", [])
    scrabble.noter_present(rene)
    assert scrabble.liste_participants == [rene]

def test_double_resident_present():
    albert = Resident("Albert", "Einstein", 214)
    benoit = Resident("Benoit", "Hamon", 407)
    volley = Activite("Volley-Ball", [])
    volley.noter_present(albert)
    volley.noter_present(benoit)
    volley.noter_present(benoit)
    assert volley.liste_participants == [albert, benoit]

def test_nombre_participations():
    corentin = Resident("Corentin", "Houssein", 128)
    denis = Resident("Denis", "Villeneuve", 104)
    loto = Activite("Loto", [corentin, denis])
    sudoku = Activite("Sudoku", [corentin])
    karate = Activite("Karaté", [denis])
    assert nombre_participations(corentin, [loto, sudoku, karate]) == 2

def test_residents_aucune_activite():
    eric = Resident("Eric", "Antoine", 201)
    florent = Resident("Florent", "Manaudou", 305)
    gaspard = Resident("Gaspard", "Guermonprez", 403)
    revue = Activite("Revue de presse", [gaspard])
    footing = Activite("Footing", [gaspard])
    assert residents_isoles([eric, florent, gaspard], [revue, footing]) == [eric, florent]


