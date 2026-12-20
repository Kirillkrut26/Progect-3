import psycopg2
from src.api import AeroplanesAPI

def create_database(database_name: str, params: dict):
    conn = psycopg2.connect(dbname="postgres", **params)
    conn.autocommit = True
    cur = conn.cursor()
    cur.execute(f"DROP DATABASE IF EXISTS {database_name}")
    cur.execute(f"CREATE DATABASE {database_name}")
    cur.close()
    conn.close()
    with psycopg2.connect(dbname = database_name, **params) as conn:
        with conn.cursor() as cur:
            cur.execute("CREATE TABLE country("
                        "id_country serial  PRIMARY KEY , "
                        "country_name varchar(100) UNIQUE NOT NULL"
                        ")")

            cur.execute("CREATE TABLE aeroplanes("
                        "id_aeroplane serial PRIMARY KEY,"
                        "aeroplane_name varchar(50),"
                        "origin_country varchar(100),"
                        "velocity  float,"
                        "baro_altitude float,"
                        "country_id int REFERENCES  country(id_country))"
                        )

def set_data_to_db(database_name: str, params: dict, counties: list):
    with psycopg2.connect(dbname=database_name, **params) as conn:
        with conn.cursor() as cur:
            api = AeroplanesAPI()
            for country in counties:
                cur.execute(
                    "INSERT INTO country (country_name) VALUES (%s) RETURNING id_country",
                    (country,),
                )
                country_id = cur.fetchone()[0]
                data = api.get_aeroplanes(country)
                for aeroplane in data:
                    cur.execute(
                        "INSERT INTO aeroplanes (aeroplane_name, origin_country, velocity, baro_altitude, country_id) VALUES (%s, %s, %s, %s, %s)",
                        (aeroplane[1], aeroplane[2], aeroplane[9], aeroplane[7], country_id),
                    )