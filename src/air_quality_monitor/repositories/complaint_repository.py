from datetime import date
import sqlite3

from air_quality_monitor.models.complaint import Complaint


class ComplaintRepository:

    def __init__(self, connection: sqlite3.Connection):
        self.connection = connection

    def add(self, complaint: Complaint) -> None:
        self.connection.execute(
            """
            INSERT INTO complaints (
                complaint_id,
                subject,
                description,
                submission_date,
                deadline,
                institution,
                has_response
            )
            VALUES (?, ?, ?, ?, ?, ?, ?)
            """,
            (
                complaint.complaint_id,
                complaint.subject,
                complaint.description,
                complaint.submission_date.isoformat(),
                complaint.deadline.isoformat(),
                complaint.institution,
                int(complaint.has_response),
            ),
        )

        self.connection.commit()

    def get_by_id(self, complaint_id: str) -> Complaint | None:
        row = self.connection.execute(
            """
            SELECT *
            FROM complaints
            WHERE complaint_id = ?
            """,
            (complaint_id,),
        ).fetchone()

        if row is None:
            return None

        return Complaint(
            complaint_id=row["complaint_id"],
            subject=row["subject"],
            description=row["description"],
            submission_date=date.fromisoformat(row["submission_date"]),
            deadline=date.fromisoformat(row["deadline"]),
            institution=row["institution"],
            has_response=bool(row["has_response"]),
        )

    def get_all(self) -> list[Complaint]:
        rows = self.connection.execute(
            """
            SELECT *
            FROM complaints
            ORDER BY complaint_id
            """
        ).fetchall()

        return [
            Complaint(
                complaint_id=row["complaint_id"],
                subject=row["subject"],
                description=row["description"],
                submission_date=date.fromisoformat(row["submission_date"]),
                deadline=date.fromisoformat(row["deadline"]),
                institution=row["institution"],
                has_response=bool(row["has_response"]),
            )
            for row in rows
        ]

    def update(self, complaint: Complaint) -> bool:
        cursor = self.connection.execute(
            """
            UPDATE complaints
            SET
                subject = ?,
                description = ?,
                submission_date = ?,
                deadline = ?,
                institution = ?,
                has_response = ?
            WHERE complaint_id = ?
            """,
            (
                complaint.subject,
                complaint.description,
                complaint.submission_date.isoformat(),
                complaint.deadline.isoformat(),
                complaint.institution,
                int(complaint.has_response),
                complaint.complaint_id,
            ),
        )

        self.connection.commit()

        return cursor.rowcount > 0

    def delete(self, complaint_id: str) -> bool:
        cursor = self.connection.execute(
            """
            DELETE FROM complaints
            WHERE complaint_id = ?
            """,
            (complaint_id,),
        )

        self.connection.commit()

        return cursor.rowcount > 0