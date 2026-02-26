import os
import sqlite3
from datetime import datetime, timedelta
import random

DB_PATH = os.path.join(os.path.dirname(__file__), "campus.db")


def create_db():
    """Create a simple SQLite database with tables and sample data.
    If the database already exists, this function returns immediately.
    """
    if os.path.exists(DB_PATH):
        return

    conn = sqlite3.connect(DB_PATH)
    c = conn.cursor()

    # footfall table: timestamp, gate, count
    c.execute(
        """CREATE TABLE footfall (
                   ts TEXT,
                   gate TEXT,
                   count INTEGER
               )"""
    )

    # shuttle performance table
    c.execute(
        """CREATE TABLE shuttle (
                   date TEXT PRIMARY KEY,
                   on_time_rate REAL
               )"""
    )

    # bins table
    c.execute(
        """CREATE TABLE bins (
                   bin_id INTEGER PRIMARY KEY,
                   level INTEGER
               )"""
    )

    # buildings table
    c.execute(
        """CREATE TABLE buildings (
                   name TEXT PRIMARY KEY,
                   occupancy_rate REAL
               )"""
    )

    # maintenance table
    c.execute(
        """CREATE TABLE maintenance (
                   asset TEXT PRIMARY KEY,
                   days_to_failure INTEGER
               )"""
    )

    # water savings table
    c.execute(
        """CREATE TABLE water (
                   date TEXT PRIMARY KEY,
                   liters_saved REAL
               )"""
    )

    # waste table
    c.execute(
        """CREATE TABLE waste (
                   date TEXT,
                   type TEXT,
                   amount REAL
               )"""
    )

    # populate with some randomized sample data
    now = datetime.now()
    gates = ["North", "South", "East", "West", "Library"]

    for i in range(24):
        ts = (now - timedelta(hours=23 - i)).strftime("%Y-%m-%d %H:00")
        for gate in gates:
            c.execute("INSERT INTO footfall VALUES (?,?,?)", (ts, gate, random.randint(50, 200)))

    # shuttle data for last week
    for i in range(7):
        d = (now - timedelta(days=i)).strftime("%Y-%m-%d")
        c.execute("INSERT INTO shuttle VALUES (?,?)", (d, round(random.uniform(0.9, 1.0), 2)))

    # bins sample
    for b in range(1, 46):
        c.execute("INSERT INTO bins VALUES (?,?)", (b, random.randint(0, 100)))

    # buildings sample
    buildings = ["Admin", "Library", "Science", "Gym", "Dorm"]
    for b in buildings:
        c.execute("INSERT INTO buildings VALUES (?,?)", (b, round(random.uniform(0.3, 0.9), 2)))

    # maintenance sample
    assets = ["Boiler", "Elevator", "HVAC"]
    for a in assets:
        c.execute("INSERT INTO maintenance VALUES (?,?)", (a, random.randint(1, 30)))

    # water
    for i in range(7):
        d = (now - timedelta(days=i)).strftime("%Y-%m-%d")
        c.execute("INSERT INTO water VALUES (?,?)", (d, random.randint(1000, 3000)))

    # waste types
    types = ["Organic", "Plastic", "Paper", "Metal"]
    for i in range(7):
        d = (now - timedelta(days=i)).strftime("%Y-%m-%d")
        for t in types:
            c.execute("INSERT INTO waste VALUES (?,?,?)", (d, t, random.randint(100, 500)))

    conn.commit()
    conn.close()


if __name__ == "__main__":
    create_db()
    print("Database created with sample data at", DB_PATH)
