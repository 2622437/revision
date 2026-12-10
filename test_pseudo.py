import main
import pytest
import hashlib

def test_hacher_tresor():
    # Préparer
    instructions: list = [
        ["Plonger dans le lagon des crevettes tigres", 4],
        ["Naviguer vers le Havre des crocodiles édentés", 2],
        ["Contourner l’Atoll de la tempête", -1],
        ["Entrer dans le repaire de la Mouette", -2],
        ["Trésor", 0],
    ]
    resultat_attendu:list =[
        ["Plonger dans le lagon des crevettes tigres", 4],
        ["Naviguer vers le Havre des crocodiles édentés", 2],
        ["Contourner l’Atoll de la tempête", -1],
        ["Entrer dans le repaire de la Mouette", -2],
        [hashlib.sha256("Trésor".encode()).hexdigest(), 0],
    ]

    # Agir
    main.hacher_tresor(instructions)

    # Vérifier
    assert instructions == resultat_attendu