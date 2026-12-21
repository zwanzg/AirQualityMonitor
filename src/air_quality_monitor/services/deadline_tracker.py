from datetime import date, timedelta

from air_quality_monitor.models.complaint import Complaint
from air_quality_monitor.repositories.complaint_repository import (
    ComplaintRepository,
)


def get_overdue_complaints(
    repository: ComplaintRepository,
    today: date | None = None,
) -> list[Complaint]:
    if today is None:
        today = date.today()

    complaints = repository.get_all()

    return [
        complaint
        for complaint in complaints
        if not complaint.has_response
        and complaint.deadline < today
    ]


def get_upcoming_deadlines(
    repository: ComplaintRepository,
    days: int = 7,
    today: date | None = None,
) -> list[Complaint]:
    if today is None:
        today = date.today()

    end_date = today + timedelta(days=days)
    complaints = repository.get_all()

    return [
        complaint
        for complaint in complaints
        if not complaint.has_response
        and today <= complaint.deadline <= end_date
    ]