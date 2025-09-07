import sqlite3

class DB:
    def __init__(self):
        self.conn = sqlite3.connect("scores.db")
        self.cursor = self.conn.cursor()
        self.cursor.execute(
            "CREATE TABLE IF NOT EXISTS scores (id INTEGER PRIMARY KEY AUTOINCREMENT, username TEXT, score INTEGER)"
        )
        self.conn.commit()

    def insert_value(self, username, score):
        self.cursor.execute(
            "INSERT INTO scores (username, score) VALUES (?, ?)", (username, score)
        )
        self.conn.commit()

    def select_values(self):
        self.cursor.execute("SELECT username, score FROM scores ORDER BY score DESC")
        return self.cursor.fetchall()

    def __del__(self):
        self.conn.close()
