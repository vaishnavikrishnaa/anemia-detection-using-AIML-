# backend/database.py

import sqlite3
from datetime import datetime

DB_NAME = "anemia.db"

def init_db():
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS reports (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        risk TEXT,
        confidence REAL,
        symptoms TEXT,
        explanation TEXT,
        heatmap_path TEXT,
        pdf_path TEXT,
        created_at TEXT
    )
    """)

    conn.commit()
    conn.close()


def save_report(risk, confidence, symptoms, explanation, heatmap, pdf):
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()

    cursor.execute("""
    INSERT INTO reports (
        risk, confidence, symptoms, explanation, heatmap_path, pdf_path, created_at
    ) VALUES (?, ?, ?, ?, ?, ?, ?)
    """, (
        risk,
        confidence,
        ", ".join(symptoms),
        " | ".join(explanation),
        heatmap,
        pdf,
        datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    ))

    conn.commit()
    conn.close()


def get_reports():
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM reports ORDER BY id DESC")
    rows = cursor.fetchall()

    conn.close()
    return rows