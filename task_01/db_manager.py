"""Модуль для работы с базой данных подписчиков."""
import sqlite3
import logging

logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')

class DBManager:
    """Класс для управления базой данных подписчиков."""
    def __init__(self, db_path: str):
        self.db_path = db_path

    def init_db(self):
        """Создает демонстрационную таблицу, если она отсутствует."""
        try:
            with sqlite3.connect(self.db_path) as conn:
                cursor = conn.cursor()
                cursor.execute('''
                    CREATE TABLE IF NOT EXISTS users (
                        id INTEGER PRIMARY KEY AUTOINCREMENT,
                        email TEXT NOT NULL UNIQUE,
                        name TEXT NOT NULL
                    )
                ''')
                conn.commit()
                logging.info("База данных успешно инициализирована.")
        except sqlite3.Error as e:
            logging.error("Ошибка при работе с SQLite: %s", e)

    def get_subscribers(self) -> list:
        """Возвращает список кортежей (email, name) всех подписчиков."""
        try:
            with sqlite3.connect(self.db_path) as conn:
                cursor = conn.cursor()
                cursor.execute("SELECT email, name FROM users")
                return cursor.fetchall()
        except sqlite3.Error as e:
            logging.error("Не удалось получить список пользователей: %s", e)
            return []
