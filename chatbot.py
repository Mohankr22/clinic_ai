from groq import Groq
import os
import sqlite3
from dotenv import load_dotenv

# Load API
load_dotenv()
client = Groq(api_key=os.getenv("GROQ_API_KEY"))

# DATABASE

def init_db():
    conn = sqlite3.connect("clinic.db")
    cursor = conn.cursor()

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS bookings (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT,
        doctor TEXT,
        date TEXT
    )
    """)

    conn.commit()
    conn.close()

init_db()


# SERVICES

def customer_service():
    return "We provide general consultation, dental, and pediatric services."

def doctor_service():
    return "Available doctors: Dr. Rao, Dr. Sharma, Dr. Priya"

def booking_service(name, doctor, date):
    conn = sqlite3.connect("clinic.db")
    cursor = conn.cursor()

    cursor.execute(
        "INSERT INTO bookings (name, doctor, date) VALUES (?, ?, ?)",
        (name, doctor, date)
    )

    conn.commit()
    conn.close()

    return f"✅ Appointment booked for {name} with {doctor} on {date}"


# MAIN FUNCTION (IMPORTANT)

def get_response(user_input):
    text = user_input.lower()

    if "service" in text:
        return customer_service()

    elif "doctor" in text:
        return doctor_service()

    elif "book" in text:
        return "Please enter: Name, Doctor, Date (Mohan, Dr. Rao, 2026-04-15)"

    elif "," in user_input:
        try:
            parts = user_input.split(",")

            if len(parts) != 3:
                return "❌ Format: Name, Doctor, Date"

            name = parts[0].strip()
            doctor = parts[1].strip()
            date = parts[2].strip()

            return booking_service(name, doctor, date)

        except:
            return "❌ Error in booking format"

    # 🤖 AI fallback
    response = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=[
            {"role": "system", "content": "You are a clinic assistant."},
            {"role": "user", "content": user_input}
        ]
    )

    return response.choices[0].message.content