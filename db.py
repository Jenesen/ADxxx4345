import sqlite3
import random
from datetime import datetime, timedelta

DB_NAME = "aquarium.db"

def connect():
    return sqlite3.connect(DB_NAME)

def now():
    return datetime.now().strftime("%Y-%m-%d %H:%M:%S")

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

def get_setting(name):
    with connect() as con:
        row = con.execute("SELECT value FROM settings WHERE name = ?", (name,)).fetchone()
    return row[0] if row else None


def set_setting(name, value):
    with connect() as con:
        con.execute("INSERT OR REPLACE INTO settings VALUES (?, ?)", (name, str(value)))

def add_measurement(temperature, heater, cooler, time=None):
    if heater and cooler:
        raise ValueError("Нагрев и охлаждение нельзя включать одновременно")
    with connect() as con:
        con.execute(
            "INSERT INTO measurements (time, temperature, heater, cooler) VALUES (?, ?, ?, ?)",
            (time or now(), temperature, int(heater), int(cooler)))


def add_event(text, time=None):
    with connect() as con:
        con.execute("INSERT INTO events (time, text) VALUES (?, ?)", (time or now(), text))


def get_measurements(limit=50):
    with connect() as con:
        return con.execute(
            "SELECT time, temperature, heater, cooler FROM measurements "
            "ORDER BY id DESC LIMIT ?", (limit,)).fetchall()


def get_events(limit=50):
    with connect() as con:
        return con.execute(
            "SELECT time, text FROM events ORDER BY id DESC LIMIT ?", (limit,)).fetchall()

def random_temperature(prev=None, heater=False, cooler=False):
    if prev is None:
        return round(random.uniform(15, 35), 1)
    drift = 0.7 if heater else -0.7 if cooler else 0
    return round(min(35, max(15, prev + drift + random.uniform(-0.5, 0.5))), 1)


def fill_random(count=50):
    min_t = float(get_setting("min_temp"))
    max_t = float(get_setting("max_temp"))
    start = datetime.now() - timedelta(minutes=count)
    for i in range(count):
        t = round(random.uniform(15, 35), 1)
        moment = (start + timedelta(minutes=i)).strftime("%Y-%m-%d %H:%M:%S")
        heater, cooler = int(t < min_t), int(t > max_t)
        add_measurement(t, heater, cooler, moment)
        if heater:
            add_event(f"Температура {t} ниже нормы: нагреватель включён", moment)
        if cooler:
            add_event(f"Температура {t} выше нормы: охлаждение включено", moment)


if __name__ == "__main__":
    init_db()
    fill_random(50)
    print("Последние измерения:")
    for row in get_measurements(5):
        print(row)
    print("Последние события:")
    for row in get_events(5):
        print(row)