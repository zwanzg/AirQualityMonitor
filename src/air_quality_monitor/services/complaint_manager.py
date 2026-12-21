from datetime import date

from air_quality_monitor.models.complaint import Complaint
from air_quality_monitor.models.institution_response import InstitutionResponse

from air_quality_monitor.repositories.complaint_repository import (
    ComplaintRepository,
)

from air_quality_monitor.repositories.institution_response_repository import (
    InstitutionResponseRepository,
)


def add_complaint(
    repository: ComplaintRepository,
    complaint: Complaint,
) -> None:

    existing = repository.get_by_id(complaint.complaint_id)

    if existing is not None:
        raise ValueError(
            f"Complaint {complaint.complaint_id} already exists."
        )

    repository.add(complaint)


def get_complaint_by_id(
    repository: ComplaintRepository,
    complaint_id: str,
) -> Complaint | None:

    return repository.get_by_id(complaint_id)


def associate_institution(
    complaint_repository: ComplaintRepository,
    response_repository: InstitutionResponseRepository,
    complaint_id: str,
    institution_name: str,
    sent_date: date,
) -> InstitutionResponse:

    complaint = complaint_repository.get_by_id(complaint_id)

    if complaint is None:
        raise ValueError(
            f"Complaint {complaint_id} does not exist."
        )

    existing = response_repository.get_by_complaint_and_institution(
        complaint_id,
        institution_name,
    )

    if existing is not None:
        raise ValueError(
            f"Institution {institution_name} is already associated "
            f"with complaint {complaint_id}."
        )

    response = InstitutionResponse(
        complaint_id=complaint_id,
        institution_name=institution_name,
        sent_date=sent_date,
    )

    response_repository.add(response)

    return response