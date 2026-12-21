from datetime import date, timedelta

from air_quality_monitor.models.complaint import Complaint


def get_overdue_complaints(
    complaints: list[Complaint],
    today: date | None = None,
) -> list[Complaint]:

    if today is None:
        today = date.today()

    return [
        complaint
        for complaint in complaints
        if not complaint.has_response and complaint.deadline < today
    ]


def get_upcoming_deadlines(
    complaints: list[Complaint],
    days: int = 7,
    today: date | None = None,
) -> list[Complaint]:

    if today is None:
        today = date.today()

    deadline_limit = today + timedelta(days=days)

    return [
        complaint
        for complaint in complaints
        if (
            not complaint.has_response
            and today <= complaint.deadline <= deadline_limit
        )
    ]