
import sqlite3
import os
from datetime import date, time

# --------------------------------------------------
# DATABASE CONFIGURATION
# --------------------------------------------------

BASE_DIR = os.path.dirname(os.path.abspath(__file__))

DB_NAME = os.path.join(BASE_DIR, "rupp_space.db")


# --------------------------------------------------
# DATABASE CONNECTION
# --------------------------------------------------

def get_connection():
    return sqlite3.connect(DB_NAME)


# --------------------------------------------------
# CREATE DATABASE TABLE
# --------------------------------------------------

def init_database():

    conn = get_connection()

    conn.execute("""
        CREATE TABLE IF NOT EXISTS bookings (
            booking_id INTEGER PRIMARY KEY,
            student_name TEXT NOT NULL,
            student_id TEXT NOT NULL,
            room TEXT NOT NULL,
            booking_date TEXT NOT NULL,
            start_time TEXT NOT NULL,
            end_time TEXT NOT NULL,
            people INTEGER NOT NULL,
            purpose TEXT,
            status TEXT NOT NULL
        )
    """)

    conn.commit()
    conn.close()


# --------------------------------------------------
# LOAD ALL BOOKINGS
# --------------------------------------------------

def load_bookings_from_db():

    conn = get_connection()

    rows = conn.execute("""
        SELECT *
        FROM bookings
        ORDER BY booking_date, start_time
    """).fetchall()

    conn.close()

    bookings = []

    for row in rows:

        bookings.append({
            "Booking ID": row[0],
            "Student Name": row[1],
            "Student ID": row[2],
            "Room": row[3],
            "Date": date.fromisoformat(row[4]),
            "Start Time": time.fromisoformat(row[5]),
            "End Time": time.fromisoformat(row[6]),
            "People": row[7],
            "Purpose": row[8],
            "Status": row[9]
        })

    return bookings


# --------------------------------------------------
# SAVE BOOKINGS
# --------------------------------------------------

def save_bookings_to_db(bookings):

    conn = get_connection()

    conn.execute("BEGIN")

    conn.execute("DELETE FROM bookings")

    conn.executemany("""
        INSERT INTO bookings (
            booking_id,
            student_name,
            student_id,
            room,
            booking_date,
            start_time,
            end_time,
            people,
            purpose,
            status
        )
        VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
    """, [
        (
            b["Booking ID"],
            b["Student Name"],
            b["Student ID"],
            b["Room"],
            b["Date"].isoformat(),
            b["Start Time"].isoformat(),
            b["End Time"].isoformat(),
            b["People"],
            b["Purpose"],
            b["Status"]
        )
        for b in bookings
    ])

    conn.commit()
    conn.close()


# --------------------------------------------------
# DATABASE INITIALIZATION
# --------------------------------------------------

init_database()