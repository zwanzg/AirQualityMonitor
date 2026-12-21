import sqlite3

from datetime import date

from air_quality_monitor.models.institution_response import InstitutionResponse


class InstitutionResponseRepository:

    def __init__(self, connection: sqlite3.Connection):
        self.connection = connection

    def add(self, response: InstitutionResponse) -> None:
        self.connection.execute(
            """
            INSERT INTO institution_responses (
                complaint_id,
                institution_name,
                sent_date,
                has_response,
                response_date,
                response_text
            )
            VALUES (?, ?, ?, ?, ?, ?)
            """,
            (
                response.complaint_id,
                response.institution_name,
                response.sent_date.isoformat(),
                int(response.has_response),
                response.response_date.isoformat()
                if response.response_date else None,
                response.response_text,
            ),
        )

        self.connection.commit()

    def get_by_complaint_and_institution(
        self,
        complaint_id: str,
        institution_name: str,
    ) -> InstitutionResponse | None:

        row = self.connection.execute(
            """
            SELECT *
            FROM institution_responses
            WHERE complaint_id = ?
            AND institution_name = ?
            """,
            (complaint_id, institution_name),
        ).fetchone()

        if row is None:
            return None

        return self._row_to_response(row)

    def get_by_complaint_id(
        self,
        complaint_id: str,
    ) -> list[InstitutionResponse]:

        rows = self.connection.execute(
            """
            SELECT *
            FROM institution_responses
            WHERE complaint_id = ?
            ORDER BY id
            """,
            (complaint_id,),
        ).fetchall()

        return [
            self._row_to_response(row)
            for row in rows
        ]

    def get_all(self) -> list[InstitutionResponse]:
        rows = self.connection.execute(
            """
            SELECT *
            FROM institution_responses
            ORDER BY id
            """
        ).fetchall()

        return [
            self._row_to_response(row)
            for row in rows
        ]

    def get_pending(self) -> list[InstitutionResponse]:
        rows = self.connection.execute(
            """
            SELECT *
            FROM institution_responses
            WHERE has_response = 0
            ORDER BY id
            """
        ).fetchall()

        return [
            self._row_to_response(row)
            for row in rows
        ]

    def update(self, response: InstitutionResponse) -> bool:
        cursor = self.connection.execute(
            """
            UPDATE institution_responses
            SET
                sent_date = ?,
                has_response = ?,
                response_date = ?,
                response_text = ?
            WHERE complaint_id = ?
            AND institution_name = ?
            """,
            (
                response.sent_date.isoformat(),
                int(response.has_response),
                response.response_date.isoformat()
                if response.response_date else None,
                response.response_text,
                response.complaint_id,
                response.institution_name,
            ),
        )

        self.connection.commit()

        return cursor.rowcount > 0

    def delete(
        self,
        complaint_id: str,
        institution_name: str,
    ) -> bool:

        cursor = self.connection.execute(
            """
            DELETE FROM institution_responses
            WHERE complaint_id = ?
            AND institution_name = ?
            """,
            (complaint_id, institution_name),
        )

        self.connection.commit()

        return cursor.rowcount > 0

    @staticmethod
    def _row_to_response(row) -> InstitutionResponse:
        return InstitutionResponse(
            complaint_id=row["complaint_id"],
            institution_name=row["institution_name"],
            sent_date=date.fromisoformat(row["sent_date"]),
            has_response=bool(row["has_response"]),
            response_date=date.fromisoformat(row["response_date"])
            if row["response_date"] else None,
            response_text=row["response_text"],
        )