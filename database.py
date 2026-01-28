import sqlite3
from werkzeug.security import generate_password_hash

DB_NAME = "users.db"

def get_connection():
    return sqlite3.connect(DB_NAME)

def create_tables():
    conn = get_connection()
    cur = conn.cursor()

    cur.execute("""
    CREATE TABLE IF NOT EXISTS users (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        username TEXT UNIQUE NOT NULL,
        password TEXT NOT NULL,
        role TEXT NOT NULL,
        email TEXT,
        mobile TEXT,
        dob TEXT,
        gender TEXT
    )
    """)

    # Permanent admin
    cur.execute("SELECT * FROM users WHERE username='admin'")
    if not cur.fetchone():
        cur.execute("""
        INSERT INTO users VALUES (NULL,?,?,?,?,?,?,?)
        """, (
            "admin",
            generate_password_hash("Admin@123"),
            "admin",
            "admin@smartcareer.com",
            "9999999999",
            "",
            ""
        ))

    conn.commit()
    conn.close()

def add_user(username: str, password: str, email: str, mobile: str) -> None:
    conn = get_connection()
    cur = conn.cursor()
    cur.execute("""
    INSERT INTO users VALUES (NULL,?,?,?,?,?,?,?)
    """, (username, password, "user", email, mobile, "", ""))
    conn.commit()
    conn.close()

def get_user(username: str) -> dict[str, str] | None:
    conn = get_connection()
    cur = conn.cursor()
    cur.execute("SELECT * FROM users WHERE username=?", (username,))
    row = cur.fetchone()
    conn.close()

    if row:
        return {
            "username": row[1],
            "password": row[2],
            "role": row[3],
            "email": row[4],
            "mobile": row[5],
            "dob": row[6],
            "gender": row[7]
        }
    return None

def get_all_users():
    conn = get_connection()
    cur = conn.cursor()
    cur.execute("SELECT username, role FROM users")
    rows = cur.fetchall()
    conn.close()
    return rows

def delete_user(username: str) -> None:
    conn = get_connection()
    cur = conn.cursor()
    cur.execute("DELETE FROM users WHERE username=?", (username,))
    conn.commit()
    conn.close()

def update_profile(username: str, email: str, mobile: str, dob: str, gender: str) -> None:
    conn = get_connection()
    cur = conn.cursor()
    cur.execute("""
    UPDATE users SET email=?, mobile=?, dob=?, gender=?
    WHERE username=?
    """, (email, mobile, dob, gender, username))
    conn.commit()
    conn.close()