import json

def stocker_fichier(donnes, nom_fichier):
    print('Stockage dans le fichier')

    with open(nom_fichier, 'w') as f:
    
        json.dump(donnes, f, indent=4)