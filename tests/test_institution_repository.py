import pytest

from air_quality_monitor.database import (
    get_connection,
    initialize_database,
)

from air_quality_monitor.models.institution import Institution

from air_quality_monitor.repositories.institution_repository import (
    InstitutionRepository,
)


@pytest.fixture
def repository(tmp_path):
    db_path = tmp_path / "test.db"

    connection = get_connection(str(db_path))
    initialize_database(connection)

    yield InstitutionRepository(connection)

    connection.close()


def create_institution():
    return Institution(
        name="Garda de Mediu",
        email="contact@gnm.ro",
    )


def test_add_institution(repository):
    institution = create_institution()

    repository.add(institution)

    saved_institution = repository.get_by_name("Garda de Mediu")

    assert saved_institution == institution


def test_get_institution_by_name(repository):
    institution = create_institution()
    repository.add(institution)

    result = repository.get_by_name("Garda de Mediu")

    assert result is not None
    assert result.name == "Garda de Mediu"
    assert result.email == "contact@gnm.ro"


def test_get_nonexistent_institution(repository):
    result = repository.get_by_name("Institutie inexistenta")

    assert result is None


def test_get_all_institutions(repository):
    first = Institution(
        name="Garda Nationala de Mediu",
        email="contact@gnm.ro",
    )

    second = Institution(
        name="Primaria Municipiului Bucuresti",
        email="contact@pmb.ro",
    )

    third = Institution(
        name="Primaria Sectorului 2",
        email="registratura@ps2.ro",
    )

    repository.add(first)
    repository.add(second)
    repository.add(third)

    results = repository.get_all()

    assert len(results) == 3

    institution_names = [institution.name for institution in results]

    assert institution_names == [
        "Garda Nationala de Mediu",
        "Primaria Municipiului Bucuresti",
        "Primaria Sectorului 2",
    ]


def test_update_institution(repository):
    institution = create_institution()
    repository.add(institution)

    updated_institution = Institution(
        name="Garda de Mediu",
        email="nou@gnm.ro",
        is_active=False,
    )

    result = repository.update(updated_institution)

    saved_institution = repository.get_by_name("Garda de Mediu")

    assert result is True
    assert saved_institution == updated_institution


def test_delete_institution(repository):
    institution = create_institution()
    repository.add(institution)

    result = repository.delete("Garda de Mediu")

    assert result is True
    assert repository.get_by_name("Garda de Mediu") is None