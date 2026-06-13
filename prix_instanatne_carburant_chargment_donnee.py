import duckdb

print('chargment dans la BDD')

connection = duckdb.connect('bdd_cours_python_avance')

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
connection.sql(sql_creation)
connection.sql('INSERT INTO prix_instante_raw '
               'SELECT * FROM read_json_auto("prix_quotidienne_gaz_elec.json")')