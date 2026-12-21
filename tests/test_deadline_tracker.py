from datetime import date

from air_quality_monitor.models.complaint import Complaint
from air_quality_monitor.services.deadline_tracker import (
    get_overdue_complaints,
    get_upcoming_deadlines,
)


def create_complaint(complaint_id, deadline, has_response=False):
    return Complaint(
        complaint_id=complaint_id,
        subject="Poluare atmosferica",
        description="Emisii suspecte in zona industriala.",
        submission_date=date(2026, 12, 1),
        deadline=deadline,
        institution="Garda de Mediu",
        has_response=has_response,
    )


def test_get_overdue_complaints():
    complaints = [
        create_complaint("0383", date(2026, 12, 10)),
        create_complaint("0384", date(2026, 12, 25)),
    ]

    overdue = get_overdue_complaints(
        complaints,
        today=date(2026, 12, 21),
    )

    assert len(overdue) == 1
    assert overdue[0].complaint_id == "0383"


def test_get_upcoming_deadlines():
    complaints = [
        create_complaint("0383", date(2026, 12, 25)),
        create_complaint("0384", date(2027, 1, 5)),
    ]

    upcoming = get_upcoming_deadlines(
        complaints,
        today=date(2026, 12, 21),
    )

    assert len(upcoming) == 1
    assert upcoming[0].complaint_id == "0383"


def test_answered_complaints_are_excluded():
    complaints = [
        create_complaint(
            "0383",
            date(2026, 12, 10),
            has_response=True,
        ),
    ]

    overdue = get_overdue_complaints(
        complaints,
        today=date(2026, 12, 21),
    )

    assert overdue == []


def test_empty_complaint_list():
    assert get_overdue_complaints(
        [],
        today=date(2026, 12, 21),
    ) == []

    assert get_upcoming_deadlines(
        [],
        today=date(2026, 12, 21),
    ) == []