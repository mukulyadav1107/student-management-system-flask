# database.py

import sqlite3
import hashlib

conn = sqlite3.connect("password_manager.db")
cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS users(
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    username TEXT UNIQUE,
    password_hash TEXT
)
""")

cursor.execute("""
CREATE TABLE IF NOT EXISTS passwords(
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    user_id INTEGER,
    website TEXT,
    email TEXT,
    password TEXT
)
""")

conn.commit()

def hash_password(password):
    return hashlib.sha256(password.encode()).hexdigest()

def register_user(username, password):
    try:
        cursor.execute(
            "INSERT INTO users(username,password_hash) VALUES (?,?)",
            (username, hash_password(password))
        )
        conn.commit()
        return True
    except:
        return False

def login_user(username, password):
    cursor.execute(
        "SELECT * FROM users WHERE username=? AND password_hash=?",
        (username, hash_password(password))
    )
    return cursor.fetchone()

def add_password(user_id, website, email, password):
    cursor.execute(
        "INSERT INTO passwords(user_id,website,email,password) VALUES (?,?,?,?)",
        (user_id, website, email, password)
    )
    conn.commit()

def get_passwords(user_id):
    cursor.execute(
        "SELECT * FROM passwords WHERE user_id=?",
        (user_id,)
    )
    return cursor.fetchall()

def delete_password(record_id):
    cursor.execute(
        "DELETE FROM passwords WHERE id=?",
        (record_id,)
    )
    conn.commit()
def get_user_id(username):
    cursor.execute(
        "SELECT id FROM users WHERE username=?",
        (username,)
    )

    result = cursor.fetchone()

    if result:
        return result[0]

    return None