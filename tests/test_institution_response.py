import pytest
from datetime import date

from air_quality_monitor.models.institution_response import InstitutionResponse


def test_create_institution_response():
    response = InstitutionResponse(
        complaint_id="0383",
        institution_name="Garda de Mediu",
        sent_date=date(2026, 12, 1),
    )

    assert response.complaint_id == "0383"
    assert response.institution_name == "Garda de Mediu"
    assert response.has_response is False
    assert response.response_date is None


def test_create_response_with_answer():
    response = InstitutionResponse(
        complaint_id="0383",
        institution_name="Garda de Mediu",
        sent_date=date(2026, 12, 1),
        has_response=True,
        response_date=date(2026, 12, 10),
        response_text="Sesizarea a fost analizată.",
    )

    assert response.has_response is True
    assert response.response_date == date(2026, 12, 10)


def test_empty_complaint_id():
    with pytest.raises(ValueError):
        InstitutionResponse(
            complaint_id=" ",
            institution_name="Garda de Mediu",
            sent_date=date(2026, 12, 1),
        )


def test_empty_institution_name():
    with pytest.raises(ValueError):
        InstitutionResponse(
            complaint_id="0383",
            institution_name=" ",
            sent_date=date(2026, 12, 1),
        )


def test_response_without_date():
    with pytest.raises(ValueError):
        InstitutionResponse(
            complaint_id="0383",
            institution_name="Garda de Mediu",
            sent_date=date(2026, 12, 1),
            has_response=True,
        )


def test_date_without_response():
    with pytest.raises(ValueError):
        InstitutionResponse(
            complaint_id="0383",
            institution_name="Garda de Mediu",
            sent_date=date(2026, 12, 1),
            response_date=date(2026, 12, 10),
        )