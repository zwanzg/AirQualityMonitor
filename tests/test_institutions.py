import pytest

from air_quality_monitor.models.institution import Institution


def test_create_institution():
    institution = Institution(
        name="Garda de Mediu",
        email="contact@gnm.ro",
    )

    assert institution.name == "Garda de Mediu"
    assert institution.email == "contact@gnm.ro"
    assert institution.is_active is True


def test_empty_institution_name():
    with pytest.raises(ValueError):
        Institution(name="   ", email="contact@gnm.ro")


def test_empty_institution_email():
    with pytest.raises(ValueError):
        Institution(name="Garda de Mediu", email="   ")