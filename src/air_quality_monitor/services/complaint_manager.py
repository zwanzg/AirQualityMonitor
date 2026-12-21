from air_quality_monitor.models.complaint import Complaint
from air_quality_monitor.models.institution_response import InstitutionResponse

from air_quality_monitor.models.complaint import Complaint
from air_quality_monitor.models.institution_response import InstitutionResponse


def add_complaint(
    complaints: list[Complaint],
    complaint: Complaint,
) -> None:

    for existing in complaints:
        if existing.complaint_id == complaint.complaint_id:
            raise ValueError("A complaint with this ID already exists.")

    complaints.append(complaint)


def get_complaint_by_id(
    complaints: list[Complaint],
    complaint_id: str,
) -> Complaint | None:

    for complaint in complaints:
        if complaint.complaint_id == complaint_id:
            return complaint

    return None


def associate_institution(
    complaints: list[Complaint],
    responses: list[InstitutionResponse],
    complaint_id: str,
    institution_name: str,
    sent_date,
) -> InstitutionResponse:

    complaint = get_complaint_by_id(complaints, complaint_id)

    if complaint is None:
        raise ValueError("Complaint does not exist.")

    for response in responses:
        if (
            response.complaint_id == complaint_id
            and response.institution_name == institution_name
        ):
            raise ValueError("Institution is already associated with this complaint.")

    response = InstitutionResponse(
        complaint_id=complaint_id,
        institution_name=institution_name,
        sent_date=sent_date,
    )

    responses.append(response)

    return response