import sqlite3

def connect_db():
    return sqlite3.connect("phr.db")

def create_table():
    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS patients (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT,
        age INTEGER,
        gender TEXT,
        blood_group TEXT,
        medical_history TEXT,
        allergies TEXT
    )
    """)

    conn.commit()
    conn.close()

def add_patient(name, age, gender, blood_group, medical_history, allergies):
    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute("""
    INSERT INTO patients 
    (name, age, gender, blood_group, medical_history, allergies)
    VALUES (?, ?, ?, ?, ?, ?)
    """, (name, age, gender, blood_group, medical_history, allergies))

    conn.commit()
    conn.close()

def fetch_patients():
    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM patients")
    rows = cursor.fetchall()

    conn.close()
    return rows
