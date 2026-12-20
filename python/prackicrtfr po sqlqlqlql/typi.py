import psycopg2
from psycopg2 import Error
from psycopg2.extensions import ISOLATION_LEVEL_AUTOCOMMIT
import datetime


DB_USER = "postgres"
DB_PASSWORD = "111"  
DB_HOST = "127.0.0.1"
DB_PORT = "5432"
DB_NAME = "postgres_db"

def create_database():
    print("1. Создание базы данных...")
    try:
        connection = psycopg2.connect(user=DB_USER, password=DB_PASSWORD, host=DB_HOST, port=DB_PORT)
        connection.set_isolation_level(ISOLATION_LEVEL_AUTOCOMMIT)
        cursor = connection.cursor()
        cursor.execute(f'DROP DATABASE IF EXISTS {DB_NAME}') 
        cursor.execute(f'CREATE DATABASE {DB_NAME}')
        print("   База данных успешно создана.")
    except (Exception, Error) as error:
        print("   Ошибка при создании БД:", error)
    finally:
        if connection:
            cursor.close()
            connection.close()

def connect_and_work():
    print("\n2. Подключение к базе и выполнение запросов...")
    connection = None
    try:
        connection = psycopg2.connect(user=DB_USER, password=DB_PASSWORD, host=DB_HOST, port=DB_PORT, database=DB_NAME)
        cursor = connection.cursor()
        
       
        print("   Информация о сервере:", connection.get_dsn_parameters(), "\n")

        
        create_table_query = """CREATE TABLE mobile 
                                (ID INT PRIMARY KEY NOT NULL, 
                                 MODEL TEXT NOT NULL, 
                                 PRICE REAL);"""
        cursor.execute(create_table_query)
        connection.commit()
        print("   Таблица mobile успешно создана.")

        
        cursor.execute("INSERT INTO mobile (ID, MODEL, PRICE) VALUES (1, 'Iphone12', 1100)")
        connection.commit()
        print("   [INSERT] 1 запись успешно вставлена")

        
        cursor.execute("SELECT * from mobile")
        print("   [SELECT] Результат:", cursor.fetchall())

        
        cursor.execute("UPDATE mobile SET price = 1500 WHERE id = 1")
        connection.commit()
        print("   [UPDATE] Запись успешно обновлена (цена изменена)")

        
        cursor.execute("DELETE from mobile WHERE id = 1")
        connection.commit()
        print("   [DELETE] Запись успешно удалена")

        
        cursor.execute("""CREATE TABLE item (
                            item_id serial NOT NULL PRIMARY KEY, 
                            item_name VARCHAR (100) NOT NULL, 
                            purchase_time timestamp NOT NULL, 
                            price INTEGER NOT NULL)""")
        connection.commit()
        
        item_purchase_time = datetime.datetime.now()
        item_tuple = (12, "Keyboard", item_purchase_time, 150)
        cursor.execute("INSERT INTO item (item_id, item_name, purchase_time, price) VALUES (%s, %s, %s, %s)", item_tuple)
        connection.commit()
        print("\n   [DATE] 1 элемент успешно добавлен в таблицу item")

        cursor.execute("SELECT purchase_time from item where item_id = 12")
        purchase_datetime = cursor.fetchone()
        print("   Дата покупки:", purchase_datetime[0].date())
        print("   Время покупки:", purchase_datetime[0].time())

    except (Exception, Error) as error:
        print("Ошибка при работе с PostgreSQL:", error)
    finally:
        if connection:
            cursor.close()
            connection.close()
            print("\nСоединение с PostgreSQL закрыто")

if __name__ == "__main__":
    create_database()
    connect_and_work()