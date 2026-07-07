import requests
import json
from bdd.db import stocker_dans_bdd
from utils.stocker_fichier import stocker_fichier
from utils.stocker_fichier import stocker_fichier
from utils.lecteur_configuration import lire_configuration
from consomation_brute_quotitienne_gaz_elec import telecharger_donnee_data_gouv
from prix_instanatne_carburant import telecharger_donnee_economie_gouv
from configuration import Configuration

fichier_base_de_donnees = '../data/bdd_cours_python_avance'

configuration = lire_configuration()  
#print('read', configuration)
for config in configuration:
    resultat = config.telecharger()
    stocker_fichier(resultat, config.fichier_cible)
    stocker_dans_bdd(config.sql_creation, config.fichier_cible, fichier_base_de_donnees, config.nom_table)   