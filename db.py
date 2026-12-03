import sqlite3

DB_NAME = "aquarium.db"

def connect():
    return sqlite3.connect(DB_NAME)

def init_db():
    with connect() as con:
        con.execute("""CREATE TABLE IF NOT EXISTS measurements (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            time TEXT NOT NULL, temperature REAL NOT NULL,
            heater INTEGER NOT NULL, cooler INTEGER NOT NULL)""")
        con.execute("""CREATE TABLE IF NOT EXISTS events (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            time TEXT NOT NULL, text TEXT NOT NULL)""")
        con.execute("""CREATE TABLE IF NOT EXISTS settings (
            name TEXT PRIMARY KEY, value TEXT NOT NULL)""")
        con.execute("INSERT OR IGNORE INTO settings VALUES ('min_temp', '20')")
        con.execute("INSERT OR IGNORE INTO settings VALUES ('max_temp', '28')")
        con.execute("INSERT OR IGNORE INTO settings VALUES ('mode', 'manual')")


if __name__ == "__main__":
    init_db()
    print("Таблицы созданы")