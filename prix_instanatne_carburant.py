import requests
from rich import print
import duckdb
import json
import time
import random 

url = 'https://data.economie.gouv.fr/api/explore/v2.1/catalog/datasets/prix-des-carburants-en-france-flux-instantane-v2/records?select=id%2Clatitude%2Clongitude%2Ccp%2Cadresse%2Cville%2Cservices%2Cgazole_prix%2Cgazole_maj%2Choraires%2Csp95_maj%2Csp95_prix%2Csp98_maj%2Csp98_prix&limit={limit}&offset={offset}'
toutes_les_data = []

#r = requests.get(url.format(limit=1,offset=0))
#r.raise_for_status()

#data = r.json()
#print(data['total_count'])
#print(data['results'])
#limit_ = 2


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
    


print(len(toutes_les_data))

print('Stockage dans le fichier')

with open('prix_quotidienne_gaz_elec.json', 'w') as f:
    
    json.dump(toutes_les_data, f, indent=4)