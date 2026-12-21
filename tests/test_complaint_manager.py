import pytest
from datetime import date

from air_quality_monitor.models.complaint import Complaint
from air_quality_monitor.models.institution_response import InstitutionResponse

from air_quality_monitor.services.complaint_manager import (
    add_complaint,
    get_complaint_by_id,
    associate_institution,
)


def create_complaint():
    return Complaint(
        complaint_id="0383",
        subject="Poluare atmosferica",
        description="Emisii suspecte in zona industriala.",
        submission_date=date(2026, 12, 1),
        deadline=date(2026, 12, 31),
        institution="Garda de Mediu",
    )


def test_add_complaint():
    complaints = []
    complaint = create_complaint()

    add_complaint(complaints, complaint)

    assert len(complaints) == 1
    assert complaints[0].complaint_id == "0383"


def test_duplicate_complaint():
    complaints = [create_complaint()]

    with pytest.raises(ValueError):
        add_complaint(complaints, create_complaint())


def test_get_complaint_by_id():
    complaints = [create_complaint()]

    result = get_complaint_by_id(complaints, "0383")

    assert result is not None
    assert result.subject == "Poluare atmosferica"


def test_complaint_not_found():
    complaints = [create_complaint()]

    result = get_complaint_by_id(complaints, "9999")

    assert result is None


def test_associate_institution():
    complaints = [create_complaint()]
    responses = []

    result = associate_institution(
        complaints,
        responses,
        "0383",
        "Primaria Sibiu",
        date(2026, 12, 2),
    )

    assert isinstance(result, InstitutionResponse)
    assert result.institution_name == "Primaria Sibiu"
    assert len(responses) == 1


def test_associate_nonexistent_complaint():
    complaints = []
    responses = []

    with pytest.raises(ValueError):
        associate_institution(
            complaints,
            responses,
            "9999",
            "Primaria Sibiu",
            date(2026, 12, 2),
        )


def test_duplicate_institution_association():
    complaints = [create_complaint()]

    responses = [
        InstitutionResponse(
            complaint_id="0383",
            institution_name="Primaria Sibiu",
            sent_date=date(2026, 12, 2),
        )
    ]

    with pytest.raises(ValueError):
        associate_institution(
            complaints,
            responses,
            "0383",
            "Primaria Sibiu",
            date(2026, 12, 3),
        )