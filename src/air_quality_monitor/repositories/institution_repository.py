import sqlite3

from air_quality_monitor.models.institution import Institution


class InstitutionRepository:

    def __init__(self, connection: sqlite3.Connection):
        self.connection = connection

    def add(self, institution: Institution) -> None:
        self.connection.execute(
            """
            INSERT INTO institutions (
                name,
                email,
                is_active
            )
            VALUES (?, ?, ?)
            """,
            (
                institution.name,
                institution.email,
                int(institution.is_active),
            ),
        )

        self.connection.commit()

    def get_by_name(self, name: str) -> Institution | None:
        row = self.connection.execute(
            """
            SELECT *
            FROM institutions
            WHERE name = ?
            """,
            (name,),
        ).fetchone()

        if row is None:
            return None

        return Institution(
            name=row["name"],
            email=row["email"],
            is_active=bool(row["is_active"]),
        )

    def get_all(self) -> list[Institution]:
        rows = self.connection.execute(
            """
            SELECT *
            FROM institutions
            ORDER BY name
            """
        ).fetchall()

        return [
            Institution(
                name=row["name"],
                email=row["email"],
                is_active=bool(row["is_active"]),
            )
            for row in rows
        ]

    def update(self, institution: Institution) -> bool:
        cursor = self.connection.execute(
            """
            UPDATE institutions
            SET
                email = ?,
                is_active = ?
            WHERE name = ?
            """,
            (
                institution.email,
                int(institution.is_active),
                institution.name,
            ),
        )

        self.connection.commit()

        return cursor.rowcount > 0

    def delete(self, name: str) -> bool:
        cursor = self.connection.execute(
            """
            DELETE FROM institutions
            WHERE name = ?
            """,
            (name,),
        )

        self.connection.commit()

        return cursor.rowcount > 0