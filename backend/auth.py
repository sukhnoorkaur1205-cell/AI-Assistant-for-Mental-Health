

import sqlite3
import hashlib
import secrets
import hmac
from pathlib import Path

# Database location
BASE_DIR = Path(__file__).resolve().parent.parent
DATABASE_DIR = BASE_DIR / "database"
DATABASE_DIR.mkdir(parents=True, exist_ok=True)

DB_PATH = DATABASE_DIR / "users.db"


# -----------------------------------------
# CREATE DATABASE TABLES
# -----------------------------------------

def create_users_table():

    with sqlite3.connect(DB_PATH) as conn:

        conn.execute("""
            CREATE TABLE IF NOT EXISTS users (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                name TEXT NOT NULL,
                email TEXT NOT NULL UNIQUE,
                password_hash TEXT NOT NULL,
                salt TEXT NOT NULL,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        """)

        conn.execute("""
            CREATE TABLE IF NOT EXISTS health_profiles (
                user_id INTEGER PRIMARY KEY,
                age INTEGER,
                dob TEXT,
                gender TEXT,
                height REAL,
                weight REAL,
                medications TEXT,
                blood_pressure TEXT,
                diabetes TEXT,
                medical_conditions TEXT,
                allergies TEXT,
                wellness_goals TEXT,
                sleep_routine TEXT,
                exercise_habits TEXT,
                FOREIGN KEY(user_id) REFERENCES users(id)
            )
        """)


# -----------------------------------------
# SECURE PASSWORD HASHING
# -----------------------------------------

def hash_password(password, salt=None):

    if salt is None:
        salt = secrets.token_hex(16)

    password_hash = hashlib.pbkdf2_hmac(
        "sha256",
        password.encode("utf-8"),
        bytes.fromhex(salt),
        600000
    )

    return password_hash.hex(), salt


# -----------------------------------------
# REGISTER USER
# -----------------------------------------

def register_user(name, email, password):

    name = name.strip()
    email = email.strip().lower()

    if not name or not email or not password:
        return False, "Please fill in all fields."

    if "@" not in email or "." not in email:
        return False, "Please enter a valid email address."

    if len(password) < 8:
        return False, "Password must contain at least 8 characters."

    password_hash, salt = hash_password(password)

    try:

        with sqlite3.connect(DB_PATH) as conn:

            conn.execute("""
                INSERT INTO users (name, email, password_hash, salt)
                VALUES (?, ?, ?, ?)
            """, (name, email, password_hash, salt))

        return True, "Account created successfully!"

    except sqlite3.IntegrityError:

        return False, "This email is already registered."


# -----------------------------------------
# AUTHENTICATE USER
# -----------------------------------------

def authenticate_user(email, password):

    email = email.strip().lower()

    with sqlite3.connect(DB_PATH) as conn:

        conn.row_factory = sqlite3.Row

        user = conn.execute("""
            SELECT id, name, email, password_hash, salt
            FROM users
            WHERE email = ?
        """, (email,)).fetchone()

    if user is None:
        return None

    password_hash, _ = hash_password(
        password, user["salt"]
    )

    if hmac.compare_digest(
        password_hash, user["password_hash"]
    ):

        return {
            "id": user["id"],
            "name": user["name"],
            "email": user["email"]
        }

    return None


# -----------------------------------------
# GET USER HEALTH PROFILE
# -----------------------------------------

def get_user_profile(user_id):

    with sqlite3.connect(DB_PATH) as conn:

        conn.row_factory = sqlite3.Row

        profile = conn.execute("""
            SELECT *
            FROM health_profiles
            WHERE user_id = ?
        """, (user_id,)).fetchone()

    if profile is None:
        return {}

    return dict(profile)


# -----------------------------------------
# SAVE OR UPDATE USER HEALTH PROFILE
# -----------------------------------------

def save_user_profile(user_id, profile):

    try:

        with sqlite3.connect(DB_PATH) as conn:

            conn.execute("""
                INSERT INTO health_profiles (
                    user_id, age, dob, gender, height, weight,
                    medications, blood_pressure, diabetes,
                    medical_conditions, allergies, wellness_goals,
                    sleep_routine, exercise_habits
                )
                VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)

                ON CONFLICT(user_id) DO UPDATE SET
                    age = excluded.age,
                    dob = excluded.dob,
                    gender = excluded.gender,
                    height = excluded.height,
                    weight = excluded.weight,
                    medications = excluded.medications,
                    blood_pressure = excluded.blood_pressure,
                    diabetes = excluded.diabetes,
                    medical_conditions = excluded.medical_conditions,
                    allergies = excluded.allergies,
                    wellness_goals = excluded.wellness_goals,
                    sleep_routine = excluded.sleep_routine,
                    exercise_habits = excluded.exercise_habits
            """, (
                user_id,
                profile.get("age"),
                profile.get("dob"),
                profile.get("gender"),
                profile.get("height"),
                profile.get("weight"),
                profile.get("medications"),
                profile.get("blood_pressure"),
                profile.get("diabetes"),
                profile.get("medical_conditions"),
                profile.get("allergies"),
                profile.get("wellness_goals"),
                profile.get("sleep_routine"),
                profile.get("exercise_habits")
            ))

        return True, "Health profile saved successfully!"

    except sqlite3.Error as e:

        return False, f"Unable to save profile: {e}"


# -----------------------------------------
# INITIALIZE DATABASE
# -----------------------------------------

create_users_table()
