import requests
from rich import print
import duckdb
import json
import time
import random 

url_api = 'https://data.economie.gouv.fr/api/explore/v2.1/catalog/datasets/prix-des-carburants-en-france-flux-instantane-v2/records?select=id%2Clatitude%2Clongitude%2Ccp%2Cadresse%2Cville%2Cservices%2Cgazole_prix%2Cgazole_maj%2Choraires%2Csp95_maj%2Csp95_prix%2Csp98_maj%2Csp98_prix&limit={limit}&offset={offset}'
fichier_cible ='prix_instantane_carburant.json'
sql_creation = """
CREATE OR REPLACE TABLE prix_instante_raw (
    id INT,
    latitude FLOAT,
    longitude FLOAT,
    cp STRING,
    adresse STRING,
    ville STRING,
    services STRING,
    gazole_prix FLOAT,
    gazole_maj TIMESTAMP,
    horaires STRING,
    sp95_maj TIMESTAMP,
    sp95_prix FLOAT,
    sp98_maj TIMESTAMP,
    sp98_prix FLOAT
)

"""
fichier_base_de_donnees = 'bdd_cours_python_avance'


def telecharger_donnee_prix_carburant(url):
    toutes_les_data = []
    total_count = 1
    step = 100
    offset = 0

    while True:
        print('offset', offset, 'len_total_Data', len(toutes_les_data), 'total count', total_count)
        r = requests.get(url.format(limit=step,offset=offset))
        r.raise_for_status()

        data = r.json()
        results = data['results']
        toutes_les_data.extend(results )
        offset += len(results )
        total_count = data['total_count']
        if not results:
            break
        if len(toutes_les_data) >= total_count:
            break
        time.sleep(random.uniform(0,2))
    
    return toutes_les_data

def stocker_fichier(donnes, nom_fichier):
    print('Stockage dans le fichier')

    with open(nom_fichier, 'w') as f:
    
        json.dump(donnes, f, indent=4)

def stocker_dans_bdd(sql,fichier, bdd):
    print('Chargement dans la BDD')

    connection = duckdb.connect(bdd)
    connection.sql(sql)
    connection.sql('INSERT INTO consommation_brute_quotidienne_gaz_lec_raw ' 
                f'SELECT * FROM read_json_auto("{fichier}")')

resultat = telecharger_donnee_prix_carburant(url_api)
stocker_fichier(resultat, fichier_cible)
stocker_dans_bdd(sql_creation, fichier_cible, fichier_base_de_donnees)   