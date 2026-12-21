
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


def run_cli(complaint_repository):
    while True:
        display_main_menu(complaint_repository)

        choice = input("Alege o opțiune: ").strip()

        if choice == "0":
            print("La revedere!")
            break

        elif choice == "1":
            print("\nMonitorizare și status")

        elif choice == "2":
            display_complaints(complaint_repository)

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
