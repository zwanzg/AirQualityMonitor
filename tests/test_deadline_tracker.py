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
from air_quality_monitor.services.deadline_tracker import (
    get_overdue_complaints,
    get_upcoming_deadlines,
)


@pytest.fixture
def repository(tmp_path):
    db_path = tmp_path / "test.db"
    connection = get_connection(str(db_path))
    initialize_database(connection)

    complaint_repository = ComplaintRepository(connection)

    complaints = [
        Complaint(
            complaint_id="0383",
            subject="Poluare atmosferica",
            description="Test description",
            submission_date=date(2026, 12, 1),
            deadline=date(2026, 12, 10),
            institution="Garda Nationala de Mediu",
        ),
        Complaint(
            complaint_id="0384",
            subject="Deseuri abandonate",
            description="Test description",
            submission_date=date(2026, 12, 1),
            deadline=date(2026, 12, 25),
            institution="Primaria Municipiului Bucuresti",
        ),
        Complaint(
            complaint_id="0385",
            subject="Poluare fonica",
            description="Test description",
            submission_date=date(2026, 12, 1),
            deadline=date(2026, 12, 30),
            institution="Primaria Sectorului 2",
        ),
        Complaint(
            complaint_id="0386",
            subject="Sesizare solutionata",
            description="Test description",
            submission_date=date(2026, 12, 1),
            deadline=date(2026, 12, 15),
            institution="Primaria Sectorului 2",
            has_response=True,
        ),
    ]

    for complaint in complaints:
        complaint_repository.add(complaint)

    yield complaint_repository

    connection.close()


def test_get_overdue_complaints(repository):
    today = date(2026, 12, 21)

    result = get_overdue_complaints(repository, today)

    assert len(result) == 1
    assert result[0].complaint_id == "0383"


def test_no_overdue_complaints(repository):
    today = date(2026, 12, 5)

    result = get_overdue_complaints(repository, today)

    assert result == []


def test_get_upcoming_deadlines(repository):
    today = date(2026, 12, 21)

    result = get_upcoming_deadlines(
        repository,
        days=7,
        today=today,
    )

    assert len(result) == 1
    assert result[0].complaint_id == "0384"


def test_upcoming_deadlines_exclude_answered_complaints(repository):
    today = date(2026, 12, 10)

    result = get_upcoming_deadlines(
        repository,
        days=7,
        today=today,
    )

    complaint_ids = [
        complaint.complaint_id
        for complaint in result
    ]

    assert "0386" not in complaint_ids