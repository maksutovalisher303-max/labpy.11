import sqlite3


def init_database():
    
    conn = sqlite3.connect("academy.db")
    cursor = conn.cursor()

    
    cursor.execute("PRAGMA foreign_keys = ON;")

   
    cursor.execute(
        """
        CREATE TABLE IF NOT EXISTS countries (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            title TEXT NOT NULL
        )
    """
    )

   
    cursor.execute(
        """
        CREATE TABLE IF NOT EXISTS cities (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            title TEXT NOT NULL,
            area REAL DEFAULT 0,
            country_id INTEGER,
            FOREIGN KEY (country_id) REFERENCES countries(id)
        )
    """
    )

    
    cursor.execute(
        """
        CREATE TABLE IF NOT EXISTS students (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            first_name TEXT NOT NULL,
            last_name TEXT NOT NULL,
            city_id INTEGER,
            FOREIGN KEY (city_id) REFERENCES cities(id)
        )
    """
    )

    
    cursor.execute("SELECT COUNT(*) FROM countries")
    if cursor.fetchone()[0] == 0:
        
        countries_data = [("Кыргызстан",), ("Германия",), ("Китай",)]
        cursor.executemany(
            "INSERT INTO countries (title) VALUES (?)", countries_data
        )

        
        cities_data = [
            ("Бишкек", 169.9, 1),
            ("Ош", 18.2, 1),
            ("Каракол", 48.0, 1),
            ("Берлин", 891.8, 2),
            ("Мюнхен", 310.4, 2),
            ("Пекин", 16410.5, 3),
            ("Шанхай", 6340.5, 3),
        ]
        cursor.executemany(
            "INSERT INTO cities (title, area, country_id) VALUES (?, ?, ?)",
            cities_data,
        )

        
        students_data = [
            ("Азамат", "Исмаилов", 1),
            ("Айпери", "Алиева", 1),
            ("Нурбек", "Токтосунов", 1),
            ("Данияр", "Садыков", 2),
            ("Елена", "Петрова", 2),
            ("Ганс", "Мюллер", 4),
            ("Лукас", "Шмидт", 4),
            ("Эмма", "Фишер", 5),
            ("Ли", "Вэй", 6),
            ("Чжан", "Мин", 6),
            ("Ван", "Фан", 6),
            ("Чэнь", "Цзе", 7),
            ("Атай", "Осмонов", 3),
            ("Бегимай", "Нурланова", 3),
            ("Анна", "Вебер", 5),
        ]
        cursor.executemany(
            "INSERT INTO students (first_name, last_name, city_id) VALUES (?, ?, ?)",
            students_data,
        )

        conn.commit()
        print("[Система] База данных успешно создана и заполнена данными.")

    conn.close()


def main_program():
    conn = sqlite3.connect("academy.db")
    cursor = conn.cursor()

    while True:
        
        print(
            "\nВы можете отобразить список учеников по выбранному id города из перечня городов ниже, для выхода из программы введите 0:"
        )
        print("-" * 110)

       
        cursor.execute("SELECT id, title FROM cities")
        cities = cursor.fetchall()

        for city in cities:
            print(f"{city[0]}. {city[1]}")

        print("-" * 110)

       
        try:
            user_input = int(input("Введите id города: "))
        except ValueError:
            print("Пожалуйста, введите корректное число.")
            continue

        
        if user_input == 0:
            print("Выход из программы. До свидания!")
            break

        
        city_ids = [city[0] for city in cities]
        if user_input not in city_ids:
            print(
                "Города с таким id нет в списке. Попробуйте снова.",
            )
            continue

        
        query = """
            SELECT s.first_name, s.last_name, co.title, ci.title, ci.area
            FROM students s
            JOIN cities ci ON s.city_id = ci.id
            JOIN countries co ON ci.country_id = co.id
            WHERE ci.id = ?
        """
        cursor.execute(query, (user_input,))
        results = cursor.fetchall()

        
        if not results:
            print(
                "\nВ выбранном городе пока нет зарегистрированных учеников.",
            )
        else:
            print(f"\nСтуденты в выбранном городе:")
            print(
                f"{'Имя':<15} | {'Фамилия':<15} | {'Страна':<15} | {'Город':<15} | {'Площадь города (кв.км)':<15}"
            )
            print("-" * 90)
            for row in results:
                print(
                    f"{row[0]:<15} | {row[1]:<15} | {row[2]:<15} | {row[3]:<15} | {row[4]:<15}"
                )

    conn.close()


if __name__ == "__main__":
    init_database()  
    main_program() 