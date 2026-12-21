
from datetime import date

from air_quality_monitor.models.complaint import Complaint
from air_quality_monitor.services.complaint_manager import (
    add_complaint,
    get_complaint_by_id,
    associate_institution,
)


def display_main_menu(repository):
    complaints_without_response = [
        complaint
        for complaint in repository.get_all()
        if not complaint.has_response
    ]

    print("\n===== AIR QUALITY MONITOR =====")
    print("1. Monitorizare și status")
    print("2. Sesizări")
    print(
        f"3. Sesizări fără răspuns: "
        f"{len(complaints_without_response)}"
    )
    print("4. Setări")
    print("0. Ieșire")


def display_complaints(repository):
    complaints = repository.get_all()

    if not complaints:
        print("\nNu există sesizări înregistrate.")
        return

    print("\n========== SESIZĂRI ==========")

    for complaint in complaints:
        response_status = (
            "Da" if complaint.has_response else "Nu"
        )

        print(
            f"{complaint.complaint_id} | "
            f"{complaint.subject} | "
            f"Termen: {complaint.deadline} | "
            f"Răspuns: {response_status}"
        )


def add_complaint_cli(repository):
    print("\n===== ADAUGARE SESIZARE =====")

    complaint_id = input("ID sesizare: ").strip()
    subject = input("Subiect: ").strip()
    description = input("Descriere: ").strip()
    institution = input("Instituție: ").strip()

    try:
        submission_date = date.fromisoformat(
            input("Data depunerii (YYYY-MM-DD): ").strip()
        )

        deadline = date.fromisoformat(
            input("Termen limită (YYYY-MM-DD): ").strip()
        )

        if not complaint_id or not subject or not description or not institution:
            print("\nToate câmpurile sunt obligatorii.")
            return

        if deadline < submission_date:
            print("\nTermenul limită nu poate preceda data depunerii.")
            return

        complaint = Complaint(
            complaint_id=complaint_id,
            subject=subject,
            description=description,
            submission_date=submission_date,
            deadline=deadline,
            institution=institution,
        )

        add_complaint(repository, complaint)

        print("\nSesizarea a fost adăugată cu succes.")

    except ValueError as error:
        print(f"\nEroare: {error}")


def search_complaint_cli(repository):
    print("\n===== CĂUTARE SESIZARE =====")

    complaint_id = input("Introdu ID-ul sesizării: ").strip()

    complaint = get_complaint_by_id(
        repository,
        complaint_id,
    )

    if complaint is None:
        print("\nSesizarea nu a fost găsită.")
        return

    print(f"\nID: {complaint.complaint_id}")
    print(f"Subiect: {complaint.subject}")
    print(f"Descriere: {complaint.description}")
    print(f"Data depunerii: {complaint.submission_date}")
    print(f"Termen limită: {complaint.deadline}")
    print(f"Instituție: {complaint.institution}")
    print(
        f"Răspuns primit: "
        f"{'Da' if complaint.has_response else 'Nu'}"
    )


def associate_institution_cli(
    complaint_repository,
    response_repository,
):
    print("\n===== ASOCIERE INSTITUȚIE =====")

    complaint_id = input("ID sesizare: ").strip()
    institution_name = input("Nume instituție: ").strip()
    sent_date_input = input(
        "Data transmiterii (YYYY-MM-DD): "
    ).strip()

    if not complaint_id or not institution_name or not sent_date_input:
        print("\nToate câmpurile sunt obligatorii.")
        return

    try:
        sent_date = date.fromisoformat(sent_date_input)

        associate_institution(
            complaint_repository,
            response_repository,
            complaint_id,
            institution_name,
            sent_date,
        )

        print("\nInstituția a fost asociată cu succes.")

    except ValueError as error:
        print(f"\nEroare: {error}")


def display_complaints_menu():
    print("\n========== SESIZĂRI ==========")
    print("1. Vizualizare toate sesizările")
    print("2. Adăugare sesizare")
    print("3. Căutare sesizare după ID")
    print("4. Asociere instituție")
    print("0. Înapoi")


def run_complaints_menu(repository, response_repository=None):
    while True:
        display_complaints_menu()

        choice = input("Alege o opțiune: ").strip()

        if choice == "0":
            break

        elif choice == "1":
            display_complaints(repository)

        elif choice == "2":
            add_complaint_cli(repository)

        elif choice == "3":
            search_complaint_cli(repository)

        elif choice == "4":
            if response_repository is None:
                print("\nRepository-ul instituțiilor nu este disponibil.")
            else:
                associate_institution_cli(
                    repository,
                    response_repository,
                )

        else:
            print("\nOpțiune invalidă.")


def run_cli(complaint_repository, response_repository=None):
    while True:
        display_main_menu(complaint_repository)

        choice = input("Alege o opțiune: ").strip()

        if choice == "0":
            print("La revedere!")
            break

        elif choice == "1":
            print("\nMonitorizare și status")

        elif choice == "2":
            run_complaints_menu(
                complaint_repository,
                response_repository,
            )

        elif choice == "3":
            complaints = [
                complaint
                for complaint in complaint_repository.get_all()
                if not complaint.has_response
            ]

            if not complaints:
                print("\nNu există sesizări fără răspuns.")
            else:
                print("\n===== SESIZĂRI FĂRĂ RĂSPUNS =====")

                for complaint in complaints:
                    print(
                        f"{complaint.complaint_id} | "
                        f"{complaint.subject} | "
                        f"Termen: {complaint.deadline}"
                    )

        elif choice == "4":
            print("\nSetări")

        else:
            print("\nOpțiune invalidă.")
