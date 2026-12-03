import sqlite3

DB_NAME = "aquarium.db"

def connect():
    return sqlite3.connect(DB_NAME)

if __name__ == "__main__":
    connect().close()
    print("База данных создана:", DB_NAME)