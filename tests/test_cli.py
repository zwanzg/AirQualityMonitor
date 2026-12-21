
from datetime import date

import pytest

from air_quality_monitor.database import (
    get_connection,
    initialize_database,
)
from air_quality_monitor.models.complaint import Complaint
from air_quality_monitor.repositories.complaint_repository import (
    ComplaintRepository,
)
from air_quality_monitor.cli import (
    display_main_menu,
    display_complaints,
    run_cli,
)


@pytest.fixture
def repository(tmp_path):
    db_path = tmp_path / "test.db"
    connection = get_connection(str(db_path))
    initialize_database(connection)

    complaint_repository = ComplaintRepository(connection)

    complaint = Complaint(
        complaint_id="0383",
        subject="Poluare atmosferica",
        description="Test description",
        submission_date=date(2026, 12, 1),
        deadline=date(2026, 12, 25),
        institution="Garda Nationala de Mediu",
    )

    complaint_repository.add(complaint)

    yield complaint_repository

    connection.close()


def test_display_main_menu(repository, capsys):
    display_main_menu(repository)

    captured = capsys.readouterr()

    assert "AIR QUALITY MONITOR" in captured.out
    assert "Sesizări fără răspuns: 1" in captured.out


def test_display_complaints(repository, capsys):
    display_complaints(repository)

    captured = capsys.readouterr()

    assert "0383" in captured.out
    assert "Poluare atmosferica" in captured.out


def test_run_cli_exit(repository, monkeypatch, capsys):
    monkeypatch.setattr("builtins.input", lambda _: "0")

    run_cli(repository)

    captured = capsys.readouterr()

    assert "La revedere!" in captured.out


def test_run_cli_invalid_option(repository, monkeypatch, capsys):
    inputs = iter(["abc", "0"])
    monkeypatch.setattr("builtins.input", lambda _: next(inputs))

    run_cli(repository)

    captured = capsys.readouterr()

    assert "Opțiune invalidă." in captured.out



def test_run_cli_menu_options(repository, monkeypatch, capsys):
    inputs = iter([
        "1",       # Monitorizare și status
        "2",       # Intră în submeniul Sesizări
        "0",       # Ieșire din submeniul Sesizări
        "3",       # Sesizări fără răspuns
        "4",       # Setări
        "0",       # Ieșire din aplicație
    ])

    monkeypatch.setattr(
        "builtins.input",
        lambda _: next(inputs),
    )

    run_cli(repository)

    captured = capsys.readouterr()

    assert "Monitorizare și status" in captured.out
    assert "SESIZĂRI" in captured.out
    assert "Sesizări fără răspuns" in captured.out
    assert "Setări" in captured.out
    assert "La revedere!" in captured.out



def test_display_complaints_empty_repository(tmp_path, capsys):
    db_path = tmp_path / "empty.db"
    connection = get_connection(str(db_path))
    initialize_database(connection)

    empty_repository = ComplaintRepository(connection)

    display_complaints(empty_repository)

    captured = capsys.readouterr()

    assert "Nu există sesizări înregistrate." in captured.out

    connection.close()
