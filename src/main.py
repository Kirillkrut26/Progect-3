import os
from dotenv import load_dotenv
from src.db_setup import create_database, set_data_to_db
from src.db_manager import DBManager

def main():
    load_dotenv()
    database_name = input("Please enter the name of your database: ")

    params = {
        "host": os.getenv("DB_HOST", "localhost"),
        "port": os.getenv("DB_PORT", "5432"),
        "user": os.getenv("DB_USER", "postgres"),
        "password": os.getenv("DB_PASSWORD"),
    }
    aneswer_country = input('Хотите ввести страны для проверки? Y/N')
    if aneswer_country.upper() == 'Y':
        countries = list(map(str.strip, input().split(",")))
    else:
        countries = [
            "Russia", "Germany", "France", "Spain", "Italy",
            "Poland", "Sweden", "Norway", "Finland", "Canada",
        ]

    create_database(database_name, params)
    set_data_to_db(database_name, params, countries)

    db = DBManager(database_name, params)

    while True:
        print(
            "\nВыбери действие:\n"
            "1 - Список стран и количество самолётов\n"
            "2 - Все самолёты\n"
            "3 - Средняя скорость самолётов\n"
            "4 - Самолёты со скоростью выше средней\n"
            "5 - Поиск самолётов по ключевому слову в позывном\n"
            "0 - Выход"
        )

        choice = input("Ваш выбор: ").strip()

        if choice == "1":
            for row in db.get_countries_and_aeroplanes_count():
                print(row)
        elif choice == "2":
            for row in db.get_all_aeroplanes():
                print(row)
        elif choice == "3":
            print(db.get_avg_speed())
        elif choice == "4":
            for row in db.get_aeroplanes_with_higher_speed():
                print(row)
        elif choice == "5":
            word = input("Введите ключевое слово: ").strip()
            for row in db.get_aeroplanes_with_keyword(word):
                print(row)
        elif choice == "0":
            break

if __name__ == "__main__":
    main()