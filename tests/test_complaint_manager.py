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

from air_quality_monitor.repositories.institution_response_repository import (
    InstitutionResponseRepository,
)

from air_quality_monitor.services.complaint_manager import (
    add_complaint,
    get_complaint_by_id,
    associate_institution,
)


@pytest.fixture
def repositories(tmp_path):
    db_path = tmp_path / "test.db"

    connection = get_connection(str(db_path))
    initialize_database(connection)

    complaint_repository = ComplaintRepository(connection)
    response_repository = InstitutionResponseRepository(connection)

    yield complaint_repository, response_repository

    connection.close()


def create_complaint():
    return Complaint(
        complaint_id="0383",
        subject="Poluare atmosferica",
        description="Emisii suspecte in zona industriala.",
        submission_date=date(2026, 12, 1),
        deadline=date(2026, 12, 15),
        institution="Garda Nationala de Mediu",
    )


def test_add_complaint(repositories):
    complaint_repository, _ = repositories

    complaint = create_complaint()

    add_complaint(complaint_repository, complaint)

    saved_complaint = complaint_repository.get_by_id("0383")

    assert saved_complaint == complaint


def test_add_duplicate_complaint(repositories):
    complaint_repository, _ = repositories

    complaint = create_complaint()

    add_complaint(complaint_repository, complaint)

    with pytest.raises(ValueError):
        add_complaint(complaint_repository, complaint)


def test_get_complaint_by_id(repositories):
    complaint_repository, _ = repositories

    complaint = create_complaint()
    complaint_repository.add(complaint)

    result = get_complaint_by_id(
        complaint_repository,
        "0383",
    )

    assert result == complaint


def test_get_nonexistent_complaint(repositories):
    complaint_repository, _ = repositories

    result = get_complaint_by_id(
        complaint_repository,
        "9999",
    )

    assert result is None


def test_associate_institution(repositories):
    complaint_repository, response_repository = repositories

    complaint = create_complaint()
    complaint_repository.add(complaint)

    result = associate_institution(
        complaint_repository,
        response_repository,
        "0383",
        "Primaria Sectorului 2",
        date(2026, 12, 1),
    )

    saved_response = response_repository.get_by_complaint_and_institution(
        "0383",
        "Primaria Sectorului 2",
    )

    assert result == saved_response
    assert result.complaint_id == "0383"
    assert result.institution_name == "Primaria Sectorului 2"
    assert result.has_response is False


def test_associate_institution_to_nonexistent_complaint(repositories):
    complaint_repository, response_repository = repositories

    with pytest.raises(ValueError):
        associate_institution(
            complaint_repository,
            response_repository,
            "9999",
            "Garda Nationala de Mediu",
            date(2026, 12, 1),
        )


def test_associate_duplicate_institution(repositories):
    complaint_repository, response_repository = repositories

    complaint = create_complaint()
    complaint_repository.add(complaint)

    associate_institution(
        complaint_repository,
        response_repository,
        "0383",
        "Garda Nationala de Mediu",
        date(2026, 12, 1),
    )

    with pytest.raises(ValueError):
        associate_institution(
            complaint_repository,
            response_repository,
            "0383",
            "Garda Nationala de Mediu",
            date(2026, 12, 2),
        )