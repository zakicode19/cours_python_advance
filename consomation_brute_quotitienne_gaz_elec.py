import requests
from rich import print
import duckdb
import json

url_api = 'https://tabular-api.data.gouv.fr/api/resources/cfc27ff9-1871-4ee8-be64-b9a290c06935/data/?Date__exact="2024-10-31"'
fichier_cible = 'consommation_brute_quotidienne_gaz_elec.json'
sql_creation = """
CREATE TABLE IF  NOT EXISTS consommation_brute_quotidienne_gaz_lec_raw (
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
fichier_base_de_donnees = 'bdd_cours_python_avance'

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

def stocker_fichier(donnes, nom_fichier):
    print('Stockage dans le fichier')

    with open(nom_fichier, 'w') as f:
    
        json.dump(donnes, f, indent=4)

print('chargement dans la BDD')

def stocker_dans_bdd(sql,fichier, bdd):
    print('Chargement dans la BDD')

    connection = duckdb.connect(bdd)
    connection.sql(sql)
    connection.sql('INSERT INTO consommation_brute_quotidienne_gaz_lec_raw ' 
                f'SELECT * FROM read_json_auto("{fichier}")')
    
resultat = telecharger_donnee_conso_gas_elec(url_api)
stocker_fichier(resultat, fichier_cible)
stocker_dans_bdd(sql_creation, fichier_cible,fichier_base_de_donnees)