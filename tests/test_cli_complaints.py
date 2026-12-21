
from datetime import date

import pytest

from air_quality_monitor.database import (
    get_connection,
    initialize_database,
)
from air_quality_monitor.repositories.complaint_repository import (
    ComplaintRepository,
)
from air_quality_monitor.cli import (
    add_complaint_cli,
    search_complaint_cli,
    run_complaints_menu,
)


@pytest.fixture
def repository(tmp_path):
    db_path = tmp_path / "test.db"
    connection = get_connection(str(db_path))
    initialize_database(connection)

    complaint_repository = ComplaintRepository(connection)

    yield complaint_repository

    connection.close()


def test_add_complaint_cli(repository, monkeypatch, capsys):
    inputs = iter([
        "0387",
        "Poluare atmosferica",
        "Descriere test",
        "Garda Nationala de Mediu",
        "2026-12-01",
        "2026-12-30",
    ])

    monkeypatch.setattr(
        "builtins.input",
        lambda _: next(inputs),
    )

    add_complaint_cli(repository)

    complaint = repository.get_by_id("0387")

    assert complaint is not None
    assert complaint.subject == "Poluare atmosferica"

    captured = capsys.readouterr()
    assert "adăugată cu succes" in captured.out


def test_add_duplicate_complaint_cli(repository, monkeypatch, capsys):
    from air_quality_monitor.models.complaint import Complaint

    repository.add(
        Complaint(
            complaint_id="0387",
            subject="Sesizare existentă",
            description="Test",
            submission_date=date(2026, 12, 1),
            deadline=date(2026, 12, 30),
            institution="Garda Nationala de Mediu",
        )
    )

    inputs = iter([
        "0387",
        "Alt subiect",
        "Altă descriere",
        "Altă instituție",
        "2026-12-01",
        "2026-12-30",
    ])

    monkeypatch.setattr(
        "builtins.input",
        lambda _: next(inputs),
    )

    add_complaint_cli(repository)

    captured = capsys.readouterr()

    assert "already exists" in captured.out
    assert repository.get_by_id("0387").subject == "Sesizare existentă"


def test_search_complaint_cli(repository, monkeypatch, capsys):
    from air_quality_monitor.models.complaint import Complaint

    repository.add(
        Complaint(
            complaint_id="0387",
            subject="Poluare atmosferica",
            description="Test",
            submission_date=date(2026, 12, 1),
            deadline=date(2026, 12, 30),
            institution="Garda Nationala de Mediu",
        )
    )

    monkeypatch.setattr(
        "builtins.input",
        lambda _: "0387",
    )

    search_complaint_cli(repository)

    captured = capsys.readouterr()

    assert "Poluare atmosferica" in captured.out
    assert "0387" in captured.out


def test_search_nonexistent_complaint_cli(repository, monkeypatch, capsys):
    monkeypatch.setattr(
        "builtins.input",
        lambda _: "9999",
    )

    search_complaint_cli(repository)

    captured = capsys.readouterr()

    assert "nu a fost găsită" in captured.out


def test_run_complaints_menu_exit(repository, monkeypatch, capsys):
    monkeypatch.setattr(
        "builtins.input",
        lambda _: "0",
    )

    run_complaints_menu(repository)

    captured = capsys.readouterr()

    assert "SESIZĂRI" in captured.out
