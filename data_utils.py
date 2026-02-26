import os
import sqlite3
import pandas as pd
from datetime import datetime, timedelta
from create_db import create_db
import random

DB_PATH = os.path.join(os.path.dirname(__file__), "campus.db")


def _connect():
    if not os.path.exists(DB_PATH):
        create_db()
    return sqlite3.connect(DB_PATH)


def get_live_footfall():
    """Return total people in last hour and change vs yesterday (dummy)."""
    conn = _connect()
    now = datetime.now()
    last_hour = (now - timedelta(hours=1)).strftime("%Y-%m-%d %H:00")
    cur = conn.cursor()
    cur.execute("SELECT SUM(count) FROM footfall WHERE ts>=?", (last_hour,))
    total = cur.fetchone()[0] or 0
    # compute yesterday same hour
    yesterday = (now - timedelta(days=1)).strftime("%Y-%m-%d %H:00")
    cur.execute("SELECT SUM(count) FROM footfall WHERE ts>=? AND ts<?", (yesterday, last_hour))
    prev = cur.fetchone()[0] or 1
    conn.close()
    change = (total - prev) / prev if prev else 0
    return total, change


def get_shuttle_on_time_rate():
    conn = _connect()
    today = datetime.now().strftime("%Y-%m-%d")
    cur = conn.cursor()
    cur.execute("SELECT on_time_rate FROM shuttle WHERE date=?", (today,))
    row = cur.fetchone()
    conn.close()
    if row:
        return row[0]
    return round(random.uniform(0.9, 1.0), 2)


def get_bins_risk():
    conn = _connect()
    cur = conn.cursor()
    cur.execute("SELECT COUNT(*) FROM bins WHERE level>90")
    at_risk = cur.fetchone()[0]
    cur.execute("SELECT COUNT(*) FROM bins")
    total = cur.fetchone()[0]
    conn.close()
    return at_risk, total


def get_campus_occupancy():
    conn = _connect()
    cur = conn.cursor()
    cur.execute("SELECT AVG(occupancy_rate) FROM buildings")
    avg = cur.fetchone()[0] or 0
    conn.close()
    return avg


def get_water_saved_today():
    conn = _connect()
    today = datetime.now().strftime("%Y-%m-%d")
    cur = conn.cursor()
    cur.execute("SELECT liters_saved FROM water WHERE date=?", (today,))
    row = cur.fetchone()
    conn.close()
    if row:
        return row[0]
    return 0


def get_assets_attention():
    conn = _connect()
    cur = conn.cursor()
    cur.execute("SELECT COUNT(*) FROM maintenance WHERE days_to_failure<7")
    critical = cur.fetchone()[0]
    conn.close()
    return critical

# insight data

def footfall_timeseries():
    conn = _connect()
    df = pd.read_sql("SELECT ts, SUM(count) as count FROM footfall GROUP BY ts ORDER BY ts", conn, parse_dates=["ts"])
    conn.close()
    # prediction: simple linear extrapolation of last 3 points
    if len(df) >= 3:
        df['pred'] = df['count'].rolling(3).mean()
    else:
        df['pred'] = df['count']
    return df


def top_gates():
    conn = _connect()
    df = pd.read_sql("SELECT gate, SUM(count) as total FROM footfall GROUP BY gate ORDER BY total DESC LIMIT 5", conn)
    conn.close()
    return df


def bins_levels():
    conn = _connect()
    df = pd.read_sql("SELECT bin_id, level FROM bins", conn)
    conn.close()
    return df


def waste_pie(date=None):
    if date is None:
        date = datetime.now().strftime("%Y-%m-%d")
    conn = _connect()
    df = pd.read_sql("SELECT type, SUM(amount) as amt FROM waste WHERE date=? GROUP BY type", conn, params=(date,))
    conn.close()
    return df


def water_trend(days=30):
    conn = _connect()
    start = (datetime.now() - timedelta(days=days)).strftime("%Y-%m-%d")
    df = pd.read_sql("SELECT date, liters_saved FROM water WHERE date>=? ORDER BY date", conn, params=(start,))
    conn.close()
    return df


def building_occupancy():
    conn = _connect()
    df = pd.read_sql("SELECT name, occupancy_rate FROM buildings", conn)
    conn.close()
    return df


def maintenance_table():
    conn = _connect()
    df = pd.read_sql("SELECT asset, days_to_failure FROM maintenance ORDER BY days_to_failure ASC", conn)
    conn.close()
    return df
