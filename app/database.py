import sqlite3
from pathlib import Path
from datetime import datetime

PROJECT_ROOT = Path(__file__).resolve().parent.parent
DATABASE_PATH = PROJECT_ROOT / "reportflow.db"

def get_connection():
    return sqlite3.connect(DATABASE_PATH)

def initialize_database():
    connection = get_connection()

    try: 
        connection.execute(
            """
            CREATE TABLE IF NOT EXISTS report_history (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                report_id TEXT NOT NULL,
                sent_at TEXT NOT NULL,
                status TEXT NOT NULL,
                error_message TEXT
            )
            """
        )

        connection.commit()

    finally:
        connection.close()

def record_history(report_id, status, error_message=None):
    initialize_database()

    sent_at = datetime.now().astimezone().isoformat(timespec="seconds")
    connection = get_connection()

    try:
        connection.execute(
            """
            INSERT INTO report_history (
                report_id,
                sent_at,
                status,
                error_message
            )
            VALUES (?, ?, ?, ?)
            """,
            (
                report_id,
                sent_at,
                status,
                error_message
            )
        )

        connection.commit()

    finally: connection.close()

if __name__ == "__main__":
    initialize_database()
    print("Banco de dados inicializado com sucesso.")