from datetime import date

from air_quality_monitor.models.institution_response import InstitutionResponse
from air_quality_monitor.services.response_tracker import get_pending_responses

def test_get_pending_responses():
  responses = [
    InstitutionResponse(
      complaint_id="0383",
      institution_name="Garda de Mediu",
      sent_date=date(2026, 12, 1),
    ),
    InstitutionResponse(
      complaint_id="0384",
      institution_name="Primaria Bucuresti",
      sent_date=date(2026, 12, 2),
      has_response=True,
      response_date=date(2026, 12, 10),
    ),
  ]
  
  pending = get_pending_responses(responses)
  assert len(pending) == 1
  assert pending[0].institution_name == "Garda de Mediu"

def test_all_responses_pending():
  responses = [
    InstitutionResponse(
      complaint_id="0383",
      institution_name="Garda de Mediu",
      sent_date=date(2026, 12, 1),
    ),
    InstitutionResponse(
      complaint_id="0384",
      institution_name="Primaria Bucuresti",
      sent_date=date(2026, 12, 2),
    ),
  ]
  pending = get_pending_responses(responses)
  assert len(pending) == 2

def test_no_pending_responses():
  responses = [
    InstitutionResponse(
      complaint_id="0383",
      institution_name="Garda de Mediu",
      sent_date=date(2026, 12, 1),
      has_response=True,
      response_date=date(2026, 12, 10),
    )
  ]
  pending = get_pending_responses(responses)
  assert pending == []

def test_empty_response_list():
  assert get_pending_responses([]) == []