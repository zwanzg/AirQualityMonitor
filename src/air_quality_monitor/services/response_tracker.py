from air_quality_monitor.models.institution_response import InstitutionResponse

from air_quality_monitor.repositories.institution_response_repository import (
    InstitutionResponseRepository,
)


def get_pending_responses(
    repository: InstitutionResponseRepository,
) -> list[InstitutionResponse]:

    return repository.get_pending()