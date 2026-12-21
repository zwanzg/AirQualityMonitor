def display_main_menu():
    print("\n===== AIR QUALITY MONITOR =====")
    print("1. Monitorizare și status")
    print("2. Sesizări")
    print("3. Sesizări fără răspuns: 0")
    print("4. Setări")
    print("0. Ieșire")

def run_cli():
        while True:
            display_main_menu()
            choice = input('Alege o optiune: ').strip()
            if choice == "0":
                print("La revedere!")
                break
            elif choice == "1":
                print("Monitorizare și status")
            elif choice == "2":
                print("Sesizări")
            elif choice == "3":
                print("Sesizări fără răspuns")
            elif choice == "4":
                print("Setări")
            else:
                print("Opțiune invalidă.")