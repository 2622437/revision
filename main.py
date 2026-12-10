import sys
import hashlib
"""
- Haché l'instruction 'trésor' dans la liste d'instructions. (fonction)
- Comparé les hash pour savoir si on a trouvé un trésor
"""

def hacher_tresor(instructions:list) -> None:
    """
    Cherche parmi les instructions et hache l'instruction 'Trésor'
    :param instructions: La liste des instructions
    :return: None
    """
    for index,sous_liste in enumerate(instructions):
        if sous_liste[0] == "Trésor":
            instructions[index][0] = hashlib.sha256("Trésor".encode()).hexdigest()

def main():
    # LISTE d'instructions
    instructions: list = [
        ["Plonger dans le lagon des crevettes tigres", 4],
        ["Naviguer vers le Havre des crocodiles édentés", 2],
        ["Contourner l’Atoll de la tempête", -1],
        ["Trésor", 0],
        ["Entrer dans le repaire de la Mouette", -2]
    ]
    # VARIABLE index -> 0
    index:int = 0

    # Hacher l'instruction Trésor
    hacher_tresor(instructions)

    while True:
        # SI déplacement DANS instruction ÉGAL 0
        if instructions[index][0] == hashlib.sha256("Trésor".encode()).hexdigest():
            # FIN
            print("Trésor")
            sys.exit(0)

        # SINON
        else:
            # AFFICHER l'instruction À L'INDEX index
            print(instructions[index][0])
            index += instructions[index][1]


if __name__ == "__main__":
    main()