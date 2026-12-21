from dataclasses import dataclass
from datetime import date


@dataclass
class Complaint:
    complaint_id: str
    subject: str
    description: str
    submission_date: date
    deadline: date
    institution: str
    has_response: bool = False

    def __post_init__(self):
        if not self.complaint_id:
            raise ValueError("Complaint ID cannot be empty.")

        if not self.subject.strip():
            raise ValueError("Subject cannot be empty.")

        if not self.institution.strip():
            raise ValueError("Institution cannot be empty.")

        if self.deadline < self.submission_date:
            raise ValueError("Deadline cannot be before submission date.")