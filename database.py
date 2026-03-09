import sqlite3
from config import DB_NAME

def setup_database():
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS users (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        username TEXT UNIQUE, password TEXT, role TEXT
    )""")
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS projects (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        date_time TEXT, site_name TEXT, fabrication REAL,
        advance REAL, material REAL, travel REAL, food REAL,
        accommodation REAL, workers INTEGER, salary REAL,
        days INTEGER, total_expense REAL, profit REAL
    )""")
    cursor.execute("INSERT OR IGNORE INTO users (username, password, role) VALUES ('admin', '1234', 'admin')")
    conn.commit()
    conn.close()