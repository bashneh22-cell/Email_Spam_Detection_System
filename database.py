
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
    """Create the detection history table and update its structure."""

    connection = get_connection()

    try:
        connection.execute("""
            CREATE TABLE IF NOT EXISTS detection_history (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                email_text TEXT NOT NULL,
                prediction TEXT NOT NULL,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                session_id TEXT
            )
        """)

        # Add session_id to existing databases if it is missing
        columns = connection.execute(
            "PRAGMA table_info(detection_history)"
        ).fetchall()

        column_names = [column["name"] for column in columns]

        if "session_id" not in column_names:
            connection.execute(
                "ALTER TABLE detection_history ADD COLUMN session_id TEXT"
            )

        connection.commit()

    finally:
        connection.close()


def get_detection_history(session_id):
    """Retrieve only the current visitor's detection records."""

    connection = get_connection()

    try:
        records = connection.execute("""
            SELECT id, email_text, prediction, created_at
            FROM detection_history
            WHERE session_id = ?
            ORDER BY id DESC
        """, (session_id,)).fetchall()

        return records

    finally:
        connection.close()


def save_detection(email_text, prediction, session_id):
    """Save a detection result for a specific visitor."""

    connection = get_connection()

    try:
        connection.execute("""
            INSERT INTO detection_history
            (email_text, prediction, session_id)
            VALUES (?, ?, ?)
        """, (email_text, prediction, session_id))

        connection.commit()

    finally:
        connection.close()


def clear_detection_history(session_id):
    """Delete only the current visitor's detection records."""

    connection = get_connection()

    try:
        connection.execute("""
            DELETE FROM detection_history
            WHERE session_id = ?
        """, (session_id,))

        connection.commit()

    finally:
        connection.close()


def get_history_statistics(session_id):
    """Retrieve statistics for a specific visitor."""

    connection = get_connection()

    try:
        statistics = connection.execute("""
            SELECT
                COUNT(*) AS total_emails,
                SUM(CASE WHEN prediction = 'SPAM' THEN 1 ELSE 0 END)
                    AS spam_count,
                SUM(CASE WHEN prediction = 'NOT SPAM' THEN 1 ELSE 0 END)
                    AS not_spam_count
            FROM detection_history
            WHERE session_id = ?
        """, (session_id,)).fetchone()

        return statistics

    finally:
        connection.close()
