from idlelib import query

import psycopg2

class DBManager:
    def __init__(self, database_name: str, params: dict):
        self.database_name = database_name
        self.params = params

    def execute_query(self, query: str, params: tuple | None = None) -> list:
        with psycopg2.connect(dbname=self.database_name, **self.params) as conn:
            with conn.cursor() as cur:
                cur.execute(query, params)
                return cur.fetchall()

    def get_countries_and_aeroplanes_count(self) -> list:
        query = """
                    SELECT c.country_name, COUNT(a.id_aeroplane)
                    FROM country AS c
                    LEFT JOIN aeroplanes AS a ON c.id_country = a.country_id
                    GROUP BY c.country_name;
                """
        return self.execute_query(query)

    def get_all_aeroplanes(self) -> list:
        query = ("SELECT c.country_name, a.aeroplane_name, a.origin_country, a.velocity, a.baro_altitude"
                 " FROM aeroplanes AS a JOIN country AS c ON a.country_id = c.id_country;")
        return self.execute_query(query)

    def get_avg_speed(self) -> list:
        query = " SELECT AVG(a.velocity) FROM aeroplanes AS a"
        return self.execute_query(query)

    def get_aeroplanes_with_higher_speed(self) -> list:
        querty = ('SELECT a.aeroplane_name, a.origin_country, a.velocity, a.baro_altitude '
                  'FROM aeroplanes AS a WHERE a.velocity > (SELECT AVG(velocity) FROM aeroplanes);;')
        return self.execute_query(querty)

    def get_aeroplanes_with_keyword(self, keyword) -> list:
        query = (
            "SELECT a.aeroplane_name, a.origin_country, a.velocity, a.baro_altitude "
            "FROM aeroplanes AS a WHERE a.aeroplane_name LIKE %s;"
        )
        return self.execute_query(query, (f"%{keyword}%",))
