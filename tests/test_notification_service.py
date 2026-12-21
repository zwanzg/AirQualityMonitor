import pytest
from datetime import date

from air_quality_monitor.models.complaint import Complaint
from air_quality_monitor.models.institution_response import InstitutionResponse

from air_quality_monitor.services.notification_service import (
    get_resend_candidates,
    prepare_ombudsman_draft,
)


def create_complaint():
    return Complaint(
        complaint_id="0383",
        subject="Poluare atmosferica",
        description="Emisii suspecte in zona industriala.",
        submission_date=date(2026, 12, 1),
        deadline=date(2026, 12, 15),
        institution="Garda de Mediu",
    )


def create_responses():
    return [
        InstitutionResponse(
            complaint_id="0383",
            institution_name="Garda de Mediu",
            sent_date=date(2026, 12, 1),
        ),
        InstitutionResponse(
            complaint_id="0383",
            institution_name="Primaria Sibiu",
            sent_date=date(2026, 12, 1),
            has_response=True,
            response_date=date(2026, 12, 10),
        ),
        InstitutionResponse(
            complaint_id="0384",
            institution_name="ANPM",
            sent_date=date(2026, 12, 2),
        ),
    ]


def test_get_resend_candidates():
    candidates = get_resend_candidates(
        create_responses(),
        "0383",
    )

    assert len(candidates) == 1
    assert candidates[0].institution_name == "Garda de Mediu"


def test_no_resend_candidates():
    candidates = get_resend_candidates(
        create_responses(),
        "9999",
    )

    assert candidates == []


def test_prepare_ombudsman_draft():
    draft = prepare_ombudsman_draft(
        create_complaint(),
        create_responses(),
        today=date(2026, 12, 21),
    )

    assert "0383" in draft
    assert "Poluare atmosferica" in draft
    assert "Garda de Mediu" in draft
    assert "Primaria Sibiu" not in draft
    assert "ANPM" not in draft


def test_prepare_draft_without_pending_responses():
    responses = [
        InstitutionResponse(
            complaint_id="0383",
            institution_name="Garda de Mediu",
            sent_date=date(2026, 12, 1),
            has_response=True,
            response_date=date(2026, 12, 10),
        ),
    ]

    with pytest.raises(ValueError):
        prepare_ombudsman_draft(
            create_complaint(),
            responses,
        )