import sqlite3
from pathlib import Path


def get_connection(db_path: str = "air_quality_monitor.db"):
    connection = sqlite3.connect(db_path)
    connection.row_factory = sqlite3.Row
    connection.execute("PRAGMA foreign_keys = ON")

    return connection


def initialize_database(connection):
    connection.executescript("""
        CREATE TABLE IF NOT EXISTS complaints (
            complaint_id TEXT PRIMARY KEY,
            subject TEXT NOT NULL,
            description TEXT NOT NULL,
            submission_date TEXT NOT NULL,
            deadline TEXT NOT NULL,
            institution TEXT NOT NULL,
            has_response INTEGER NOT NULL DEFAULT 0
        );

        CREATE TABLE IF NOT EXISTS institutions (
            name TEXT PRIMARY KEY,
            email TEXT NOT NULL,
            is_active INTEGER NOT NULL DEFAULT 1
        );

        CREATE TABLE IF NOT EXISTS institution_responses (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            complaint_id TEXT NOT NULL,
            institution_name TEXT NOT NULL,
            sent_date TEXT NOT NULL,
            has_response INTEGER NOT NULL DEFAULT 0,
            response_date TEXT,
            response_text TEXT,

            FOREIGN KEY (complaint_id)
                REFERENCES complaints(complaint_id),

            UNIQUE (complaint_id, institution_name)
        );
    """)

    connection.commit()