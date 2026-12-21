from datetime import date
from air_quality_monitor.models.complaint import Complaint
import pytest


def test_create_complaint():
  complaint = Complaint(
    complaint_id='0353',
    subject='Poluare aer',
    description='Depasirea nivelului de PM2.5',
    submission_date=date(2026, 12, 21),
    deadline=date(2027, 1, 20),
    institution='Garda de Mediu',
  )
  assert complaint.complaint_id == '0353'
  assert complaint.institution == 'Garda de Mediu'
  assert complaint.has_response is False



def test_complaint_response_status():
  complaint = Complaint(
    complaint_id='0354',
    subject='Test',
    description='Test description',
    submission_date=date(2026, 12, 21),
    deadline=date(2027, 1, 20),
    institution='ANPM',
    has_response=True
  )
  assert complaint.has_response is True

def test_empty_complaint_id():
    with pytest.raises(ValueError):
        Complaint(
            complaint_id="",
            subject="Test",
            description="Test",
            submission_date=date(2026, 12, 21),
            deadline=date(2027, 1, 20),
            institution="ANPM",
        )


def test_empty_subject():
    with pytest.raises(ValueError):
        Complaint(
            complaint_id="0385",
            subject="   ",
            description="Test",
            submission_date=date(2026, 12, 21),
            deadline=date(2027, 1, 20),
            institution="ANPM",
        )


def test_deadline_before_submission():
    with pytest.raises(ValueError):
        Complaint(
            complaint_id="0386",
            subject="Test",
            description="Test",
            submission_date=date(2026, 12, 21),
            deadline=date(2026, 12, 20),
            institution="ANPM",
        )