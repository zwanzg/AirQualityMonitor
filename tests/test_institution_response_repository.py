import pytest

from datetime import date

from air_quality_monitor.database import (
    get_connection,
    initialize_database,
)

from air_quality_monitor.models.complaint import Complaint
from air_quality_monitor.models.institution_response import InstitutionResponse

from air_quality_monitor.repositories.complaint_repository import (
    ComplaintRepository,
)

from air_quality_monitor.repositories.institution_response_repository import (
    InstitutionResponseRepository,
)


@pytest.fixture
def repository(tmp_path):
    db_path = tmp_path / "test.db"

    connection = get_connection(str(db_path))
    initialize_database(connection)

    complaint_repository = ComplaintRepository(connection)

    complaint_repository.add(
        Complaint(
            complaint_id="0383",
            subject="Poluare atmosferica",
            description="Emisii suspecte in zona industriala.",
            submission_date=date(2026, 12, 1),
            deadline=date(2026, 12, 15),
            institution="Garda Nationala de Mediu",
        )
    )

    complaint_repository.add(
        Complaint(
            complaint_id="0384",
            subject="Deseuri abandonate",
            description="Deseuri depozitate ilegal.",
            submission_date=date(2026, 12, 2),
            deadline=date(2026, 12, 16),
            institution="Primaria Sectorului 2",
        )
    )

    yield InstitutionResponseRepository(connection)

    connection.close()


def create_response():
    return InstitutionResponse(
        complaint_id="0383",
        institution_name="Garda Nationala de Mediu",
        sent_date=date(2026, 12, 1),
    )


def test_add_response(repository):
    response = create_response()

    repository.add(response)

    saved_response = repository.get_by_complaint_and_institution(
        "0383",
        "Garda Nationala de Mediu",
    )

    assert saved_response == response


def test_get_response_by_complaint_and_institution(repository):
    response = create_response()
    repository.add(response)

    result = repository.get_by_complaint_and_institution(
        "0383",
        "Garda Nationala de Mediu",
    )

    assert result is not None
    assert result.complaint_id == "0383"
    assert result.institution_name == "Garda Nationala de Mediu"


def test_get_nonexistent_response(repository):
    result = repository.get_by_complaint_and_institution(
        "9999",
        "Institutie inexistenta",
    )

    assert result is None


def test_get_by_complaint_id(repository):
    first = create_response()

    second = InstitutionResponse(
        complaint_id="0383",
        institution_name="Primaria Municipiului Bucuresti",
        sent_date=date(2026, 12, 2),
    )

    third = InstitutionResponse(
        complaint_id="0384",
        institution_name="Primaria Sectorului 2",
        sent_date=date(2026, 12, 2),
    )

    repository.add(first)
    repository.add(second)
    repository.add(third)

    results = repository.get_by_complaint_id("0383")

    assert len(results) == 2
    assert results[0].institution_name == "Garda Nationala de Mediu"
    assert results[1].institution_name == "Primaria Municipiului Bucuresti"


def test_get_all_responses(repository):
    first = create_response()

    second = InstitutionResponse(
        complaint_id="0384",
        institution_name="Primaria Sectorului 2",
        sent_date=date(2026, 12, 2),
    )

    repository.add(first)
    repository.add(second)

    results = repository.get_all()

    assert len(results) == 2


def test_get_pending_responses(repository):
    pending = create_response()

    answered = InstitutionResponse(
        complaint_id="0383",
        institution_name="Primaria Municipiului Bucuresti",
        sent_date=date(2026, 12, 1),
        has_response=True,
        response_date=date(2026, 12, 10),
        response_text="Sesizarea a fost analizata.",
    )

    repository.add(pending)
    repository.add(answered)

    results = repository.get_pending()

    assert len(results) == 1
    assert results[0].institution_name == "Garda Nationala de Mediu"


def test_update_response(repository):
    response = create_response()
    repository.add(response)

    updated_response = InstitutionResponse(
        complaint_id="0383",
        institution_name="Garda Nationala de Mediu",
        sent_date=date(2026, 12, 1),
        has_response=True,
        response_date=date(2026, 12, 10),
        response_text="Sesizarea a fost analizata.",
    )

    result = repository.update(updated_response)

    saved_response = repository.get_by_complaint_and_institution(
        "0383",
        "Garda Nationala de Mediu",
    )

    assert result is True
    assert saved_response == updated_response


def test_delete_response(repository):
    response = create_response()
    repository.add(response)

    result = repository.delete(
        "0383",
        "Garda Nationala de Mediu",
    )

    assert result is True

    saved_response = repository.get_by_complaint_and_institution(
        "0383",
        "Garda Nationala de Mediu",
    )

    assert saved_response is None