import sqlite3

import pytest

from air_quality_monitor.database import (
    get_connection,
    initialize_database,
)


def test_database_connection(tmp_path):
    db_path = tmp_path / "test.db"

    connection = get_connection(str(db_path))

    assert isinstance(connection, sqlite3.Connection)
    assert db_path.exists()

    connection.close()


def test_initialize_database():
    connection = sqlite3.connect(":memory:")

    initialize_database(connection)

    tables = connection.execute("""
        SELECT name
        FROM sqlite_master
        WHERE type = 'table'
    """).fetchall()

    table_names = {row[0] for row in tables}

    assert "complaints" in table_names
    assert "institutions" in table_names
    assert "institution_responses" in table_names

    connection.close()


def test_initialize_database_is_idempotent(tmp_path):
    db_path = tmp_path / "test.db"
    connection = get_connection(str(db_path))

    initialize_database(connection)
    initialize_database(connection)

    tables = connection.execute("""
        SELECT name
        FROM sqlite_master
        WHERE type = 'table'
        AND name NOT LIKE 'sqlite_%'
    """).fetchall()

    assert len(tables) == 3

    table_names = {row["name"] for row in tables}

    assert table_names == {
        "complaints",
        "institutions",
        "institution_responses",
    }

    connection.close()


def test_foreign_key_constraint():
    connection = get_connection(":memory:")

    initialize_database(connection)

    with pytest.raises(sqlite3.IntegrityError):
        connection.execute("""
            INSERT INTO institution_responses (
                complaint_id,
                institution_name,
                sent_date
            )
            VALUES (?, ?, ?)
        """, ("9999", "Garda de Mediu", "2026-12-21"))

    connection.close()


def test_unique_institution_response():
    connection = get_connection(":memory:")

    initialize_database(connection)

    connection.execute("""
        INSERT INTO complaints (
            complaint_id,
            subject,
            description,
            submission_date,
            deadline,
            institution
        )
        VALUES (?, ?, ?, ?, ?, ?)
    """, (
        "0383",
        "Poluare atmosferica",
        "Emisii suspecte.",
        "2026-12-01",
        "2026-12-31",
        "Garda de Mediu",
    ))

    connection.execute("""
        INSERT INTO institution_responses (
            complaint_id,
            institution_name,
            sent_date
        )
        VALUES (?, ?, ?)
    """, ("0383", "Garda de Mediu", "2026-12-01"))

    with pytest.raises(sqlite3.IntegrityError):
        connection.execute("""
            INSERT INTO institution_responses (
                complaint_id,
                institution_name,
                sent_date
            )
            VALUES (?, ?, ?)
        """, ("0383", "Garda de Mediu", "2026-12-02"))

    connection.close()