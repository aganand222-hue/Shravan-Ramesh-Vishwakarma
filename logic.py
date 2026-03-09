import sqlite3
from datetime import datetime
from config import DB_NAME

def calculate_metrics(entries):
    try:
        d = [e.get() for e in entries]
        # Calculation: ((Food + Accomm + (Workers * Salary)) * Days) + Material + Travel
        exp = ((float(d[5]) + float(d[6]) + (float(d[7]) * float(d[8]))) * float(d[9])) + float(d[3]) + float(d[4])
        prof = float(d[1]) - exp
        return exp, prof
    except:
        return None, None

def get_all_projects(search_key=""):
    conn = sqlite3.connect(DB_NAME)
    cur = conn.cursor()
    if search_key:
        cur.execute("SELECT * FROM projects WHERE site_name LIKE ?", (f'%{search_key}%',))
    else:
        cur.execute("SELECT * FROM projects")
    rows = cur.fetchall()
    conn.close()
    return rows