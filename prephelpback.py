import sqlite3
import os
import sys


if getattr(sys, 'frozen', False):
    base_dir=os.path.dirname(sys.executable)
else:
    base_dir=os.path.dirname(os.path.abspath(__file__))
database_path = os.path.join(base_dir, "backend.db")

def main():
    with sqlite3.connect(database_path)as database:
        cursor=database.cursor()
        cursor.execute(""" CREATE TABLE IF NOT EXISTS hours(
        id INTEGER PRIMARY KEY
        date TEXT
        subjects TEXT
        hours REAL
        """)