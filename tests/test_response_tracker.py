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

from air_quality_monitor.services.response_tracker import (
    get_pending_responses,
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

    response_repository = InstitutionResponseRepository(connection)

    yield response_repository

    connection.close()


def create_responses(repository):
    pending = InstitutionResponse(
        complaint_id="0383",
        institution_name="Garda Nationala de Mediu",
        sent_date=date(2026, 12, 1),
    )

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


def test_get_pending_responses(repository):
    create_responses(repository)

    results = get_pending_responses(repository)

    assert len(results) == 1
    assert results[0].institution_name == "Garda Nationala de Mediu"
    assert results[0].has_response is False


def test_no_pending_responses(repository):
    answered = InstitutionResponse(
        complaint_id="0383",
        institution_name="Primaria Sectorului 2",
        sent_date=date(2026, 12, 1),
        has_response=True,
        response_date=date(2026, 12, 10),
        response_text="Sesizarea a fost analizata.",
    )

    repository.add(answered)

    results = get_pending_responses(repository)

    assert results == []


def test_get_pending_responses_after_update(repository):
    create_responses(repository)

    pending = repository.get_by_complaint_and_institution(
        "0383",
        "Garda Nationala de Mediu",
    )

    updated = InstitutionResponse(
        complaint_id=pending.complaint_id,
        institution_name=pending.institution_name,
        sent_date=pending.sent_date,
        has_response=True,
        response_date=date(2026, 12, 21),
        response_text="Raspuns primit.",
    )

    repository.update(updated)

    results = get_pending_responses(repository)

    assert results == []