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

from air_quality_monitor.services.notification_service import (
    get_resend_candidates,
    prepare_ombudsman_draft,
)


@pytest.fixture
def repositories(tmp_path):
    db_path = tmp_path / "test.db"

    connection = get_connection(str(db_path))
    initialize_database(connection)

    complaint_repository = ComplaintRepository(connection)
    response_repository = InstitutionResponseRepository(connection)


    complaint_repository.add(
    Complaint(
        complaint_id="0384",
        subject="Test complaint 0384",
        description="Test description",
        submission_date=date(2026, 12, 1),
        deadline=date(2026, 12, 30),
        institution="Primaria Municipiului Bucuresti",
    )
)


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


def create_responses(repository):
    responses = [
        InstitutionResponse(
            complaint_id="0383",
            institution_name="Garda Nationala de Mediu",
            sent_date=date(2026, 12, 1),
        ),
        InstitutionResponse(
            complaint_id="0383",
            institution_name="Primaria Sectorului 2",
            sent_date=date(2026, 12, 1),
            has_response=True,
            response_date=date(2026, 12, 10),
        ),
        InstitutionResponse(
            complaint_id="0384",
            institution_name="Primaria Municipiului Bucuresti",
            sent_date=date(2026, 12, 2),
        ),
    ]

    for response in responses:
        repository.add(response)


def test_get_resend_candidates(repositories):
    _, response_repository = repositories

    create_responses(response_repository)

    candidates = get_resend_candidates(
        response_repository,
        "0383",
    )

    assert len(candidates) == 1
    assert candidates[0].institution_name == "Garda Nationala de Mediu"


def test_no_resend_candidates(repositories):
    _, response_repository = repositories

    create_responses(response_repository)

    candidates = get_resend_candidates(
        response_repository,
        "9999",
    )

    assert candidates == []


def test_prepare_ombudsman_draft(repositories):
    _, response_repository = repositories

    create_responses(response_repository)

    draft = prepare_ombudsman_draft(
        create_complaint(),
        response_repository,
        today=date(2026, 12, 21),
    )

    assert "0383" in draft
    assert "Poluare atmosferica" in draft
    assert "Garda Nationala de Mediu" in draft
    assert "Primaria Sectorului 2" not in draft
    assert "Primaria Municipiului Bucuresti" not in draft


def test_prepare_draft_without_pending_responses(repositories):
    _, response_repository = repositories

    response_repository.add(
        InstitutionResponse(
            complaint_id="0383",
            institution_name="Garda Nationala de Mediu",
            sent_date=date(2026, 12, 1),
            has_response=True,
            response_date=date(2026, 12, 10),
        )
    )

    with pytest.raises(ValueError):
        prepare_ombudsman_draft(
            create_complaint(),
            response_repository,
        )