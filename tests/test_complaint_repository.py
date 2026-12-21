import pytest
from datetime import date

from air_quality_monitor.database import (
    get_connection,
    initialize_database,
)

from air_quality_monitor.models.complaint import Complaint

from air_quality_monitor.repositories.complaint_repository import (
    ComplaintRepository,
)


@pytest.fixture
def repository(tmp_path):
    db_path = tmp_path / "test.db"

    connection = get_connection(str(db_path))
    initialize_database(connection)

    yield ComplaintRepository(connection)

    connection.close()


def create_complaint():
    return Complaint(
        complaint_id="0383",
        subject="Poluare atmosferica",
        description="Emisii suspecte in zona industriala.",
        submission_date=date(2026, 12, 1),
        deadline=date(2026, 12, 15),
        institution="Garda de Mediu",
    )


def test_add_complaint(repository):
    complaint = create_complaint()

    repository.add(complaint)

    saved_complaint = repository.get_by_id("0383")

    assert saved_complaint == complaint


def test_get_complaint_by_id(repository):
    complaint = create_complaint()
    repository.add(complaint)

    result = repository.get_by_id("0383")

    assert result is not None
    assert result.complaint_id == "0383"
    assert result.subject == "Poluare atmosferica"


def test_get_nonexistent_complaint(repository):
    result = repository.get_by_id("9999")

    assert result is None


def test_get_all_complaints(repository):
    first = create_complaint()

    second = Complaint(
        complaint_id="0384",
        subject="Deseuri abandonate",
        description="Deseuri depozitate ilegal.",
        submission_date=date(2026, 12, 2),
        deadline=date(2026, 12, 16),
        institution="Primaria Sibiu",
    )

    repository.add(first)
    repository.add(second)

    results = repository.get_all()

    assert len(results) == 2
    assert results[0].complaint_id == "0383"
    assert results[1].complaint_id == "0384"


def test_update_complaint(repository):
    complaint = create_complaint()
    repository.add(complaint)

    updated_complaint = Complaint(
        complaint_id="0383",
        subject="Poluare atmosferica - actualizare",
        description="Descriere actualizata.",
        submission_date=date(2026, 12, 1),
        deadline=date(2026, 12, 20),
        institution="Garda de Mediu",
        has_response=True,
    )

    result = repository.update(updated_complaint)

    saved_complaint = repository.get_by_id("0383")

    assert result is True
    assert saved_complaint == updated_complaint


def test_delete_complaint(repository):
    complaint = create_complaint()
    repository.add(complaint)

    result = repository.delete("0383")

    assert result is True
    assert repository.get_by_id("0383") is None
    