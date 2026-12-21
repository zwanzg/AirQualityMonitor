from datetime import date

from air_quality_monitor.models.complaint import Complaint
from air_quality_monitor.models.institution_response import InstitutionResponse

from air_quality_monitor.repositories.institution_response_repository import (
    InstitutionResponseRepository,
)

from air_quality_monitor.services.response_tracker import get_pending_responses


def get_resend_candidates(
    repository: InstitutionResponseRepository,
    complaint_id: str,
) -> list[InstitutionResponse]:

    pending = get_pending_responses(repository)

    return [
        response
        for response in pending
        if response.complaint_id == complaint_id
    ]


def prepare_ombudsman_draft(
    complaint: Complaint,
    repository: InstitutionResponseRepository,
    today: date | None = None,
) -> str:

    if today is None:
        today = date.today()

    pending = get_resend_candidates(
        repository,
        complaint.complaint_id,
    )

    if not pending:
        raise ValueError("No pending institutional responses found.")

    institutions = "\n".join(
        f"- {response.institution_name} (sent: {response.sent_date})"
        for response in pending
    )

    return f"""
CATRE: AVOCATUL POPORULUI

SUBIECT: Solicitare privind lipsa unui raspuns la o sesizare

Subsemnatul, doresc sa semnalez lipsa unui raspuns din partea
institutiilor mentionate mai jos, in legatura cu sesizarea
cu numarul {complaint.complaint_id}.

Subiectul sesizarii: {complaint.subject}

Descriere:
{complaint.description}

Data depunerii: {complaint.submission_date}
Termenul de raspuns: {complaint.deadline}

Institutii de la care nu am primit raspuns:
{institutions}

Data pregatirii documentului: {today}

Va rog sa analizati situatia prezentata si sa imi comunicati
daca aceasta intra in sfera competentelor institutiei dumneavoastra.

Cu respect,
[NUME SI PRENUME]
[DATE DE CONTACT]
""".strip()