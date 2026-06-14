import requests
import json
from bdd.db import stocker_dans_bdd
from utils.stocker_fichier import stocker_fichier

url_api = 'https://tabular-api.data.gouv.fr/api/resources/cfc27ff9-1871-4ee8-be64-b9a290c06935/data/?Date__exact="2024-10-31"'
fichier_cible = '../data/consommation_brute_quotidienne_gaz_elec.json'
nom_table = 'consommation_brute_quotidienne_gaz_lec_raw'
sql_creation = """
CREATE OR REPLACE TABLE  consommation_brute_quotidienne_gaz_lec_raw (
    "__id" INT,
    "Date - Heure" TIMESTAMP,
    "Date" DATE,
    "Heure" STRING,
    "Consommation brute gaz (MW PCS 0°C) - NaTran" INT,
    "Statut - NaTran" STRING,
    "Consommation brute gaz (MW PCS 0°C) - Teréga" INT,
    "Statut - Teréga" STRING,
    "Consommation brute gaz totale (MW PCS 0°C)" INT,
    "Consommation brute électricité (MW) - RTE" INT,
    "Statut - RTE" STRING,
    "Consommation brute totale (MW)" INT,
    "flag_ignore" BOOL
)
"""
fichier_base_de_donnees = '../data/bdd_cours_python_avance'

def telecharger_donnee_conso_gas_elec(url):
    toutes_les_data = []

    print('Tlelecharge les donnees')

    while url:
        r = requests.get(url)
        r.raise_for_status()

        data = r.json()

        print('page', data['meta']['page'])
        toutes_les_data += data['data']
        url = data['links'].get('next')

    return toutes_les_data
    
resultat = telecharger_donnee_conso_gas_elec(url_api)
stocker_fichier(resultat, fichier_cible)
stocker_dans_bdd(sql_creation, fichier_cible,fichier_base_de_donnees, nom_table)