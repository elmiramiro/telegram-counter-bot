import sqlite3


class Database:
    def __init__(self, db_name="counter.db"):
        self.conn = sqlite3.connect(db_name, check_same_thread=False)
        self.cursor = self.conn.cursor()
        self.create_tables()

    def create_tables(self):
        self.cursor.execute("""
            CREATE TABLE IF NOT EXISTS counters (
                user_id INTEGER PRIMARY KEY,
                count INTEGER DEFAULT 0
            );
        """)
        self.conn.commit()

    def get_count(self, user_id):
        self.cursor.execute(
            "SELECT count FROM counters WHERE user_id = ?",
            (user_id,)
        )
        row = self.cursor.fetchone()

        if row is None:
            self.cursor.execute(
                "INSERT INTO counters (user_id, count) VALUES (?, 0)",
                (user_id,)
            )
            self.conn.commit()
            return 0

        return row[0]

    def increment(self, user_id):
        value = self.get_count(user_id) + 1
        self.cursor.execute(
            "UPDATE counters SET count = ? WHERE user_id = ?",
            (value, user_id)
        )
        self.conn.commit()
        return value

    def reset(self, user_id):
        self.get_count(user_id)
        self.cursor.execute(
            "UPDATE counters SET count = 0 WHERE user_id = ?",
            (user_id,)
        )
        self.conn.commit()
        return 0
