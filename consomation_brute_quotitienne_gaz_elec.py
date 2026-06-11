import requests
from rich import print
import duckdb
import json

url = 'https://tabular-api.data.gouv.fr/api/resources/cfc27ff9-1871-4ee8-be64-b9a290c06935/data/?Date__exact="2024-10-31"'
toutes_les_data = []
while url:
    r = requests.get(url)
    r.raise_for_status()

    data = r.json()

    print('page', data['meta']['page'])
    toutes_les_data += data['data']
    url = data['links'].get('next')

print(toutes_les_data)
print(len(toutes_les_data))

print('Stockage dans le fichier')

with open('consommation_brute_quotidienne_gaz_elec.json', 'w') as f:
    
    json.dump(toutes_les_data, f, indent=4)

print('chargement dans la BDD')

connection = duckdb.connect('bdd_cours_python_avance')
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

connection.sql(sql_creation)
connection.sql('INSERT INTO consommation_brute_quotidienne_gaz_lec_raw ' 
               'SELECT * FROM read_json_auto("consommation_brute_quotidienne_gaz_elec.json")')