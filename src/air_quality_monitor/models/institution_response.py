from dataclasses import dataclass
from datetime import date

@dataclass
class InstitutionResponse:
  complaint_id: str
  institution_name: str
  sent_date: date
  has_response: bool = False
  response_date: date | None = None
  response_text: str | None = None

  def __post_init__(self):
      if not self.complaint_id.strip():
          raise ValueError("Complaint ID cannot be empty.")

      if not self.institution_name.strip():
          raise ValueError("Institution name cannot be empty.")

      if self.has_response and self.response_date is None:
          raise ValueError("Response date is required when a response exists.")

      if not self.has_response and self.response_date is not None:
          raise ValueError("Response date cannot exist without a response.")