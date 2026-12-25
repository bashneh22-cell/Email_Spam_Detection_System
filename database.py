import sqlite3
import os

# Get the project directory
BASE_DIR = os.path.dirname(os.path.abspath(__file__))

# Database file location
DATABASE_PATH = os.path.join(BASE_DIR, "detection_history.db")


def get_connection():
    """Create a connection to the SQLite database."""
    connection = sqlite3.connect(DATABASE_PATH)
    connection.row_factory = sqlite3.Row
    return connection


def initialize_database():
    """Create the detection history table if it does not exist."""

    connection = get_connection()

    connection.execute("""
        CREATE TABLE IF NOT EXISTS detection_history (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            email_text TEXT NOT NULL,
            prediction TEXT NOT NULL,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    """)

    connection.commit()
    connection.close()


def get_detection_history():
    """Retrieve all detection records, newest first."""

    connection = get_connection()

    records = connection.execute("""
        SELECT id, email_text, prediction, created_at
        FROM detection_history
        ORDER BY id DESC
    """).fetchall()

    connection.close()

    return records

# Clear Detection History Section

def clear_detection_history():
    """Delete all records from the detection history."""

    connection = get_connection()

    try:
        connection.execute("DELETE FROM detection_history")
        connection.commit()

    finally:
        connection.close()

# Detection History Statistic Summary
def get_history_statistics():
    """Retrieve detection history statistics."""

    connection = get_connection()

    try:
        statistics = connection.execute("""
            SELECT
                COUNT(*) AS total_emails,
                SUM(CASE WHEN prediction = 'SPAM' THEN 1 ELSE 0 END) AS spam_count,
                SUM(CASE WHEN prediction = 'NOT SPAM' THEN 1 ELSE 0 END) AS not_spam_count
            FROM detection_history
        """).fetchone()

        return statistics

    finally:
        connection.close()
