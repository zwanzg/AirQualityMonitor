from pathlib import Path

from air_quality_monitor.database import (
    get_connection,
    initialize_database,
)
from air_quality_monitor.repositories.complaint_repository import (
    ComplaintRepository,
)
from air_quality_monitor.cli import run_cli

from air_quality_monitor.repositories.institution_response_repository import (
    InstitutionResponseRepository,
)

def main():
    data_directory = Path("data")
    data_directory.mkdir(exist_ok=True)

    db_path = data_directory / "air_quality_monitor.db"

    connection = get_connection(str(db_path))
    initialize_database(connection)

    try:
        complaint_repository = ComplaintRepository(connection)
        response_repository = InstitutionResponseRepository(connection)

        run_cli(
            complaint_repository,
            response_repository,
        )

    finally:
        connection.close()


if __name__ == "__main__":
    main()

# La multi ani mie, 25.12.2026