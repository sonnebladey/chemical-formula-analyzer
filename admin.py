from utils.substances import (
    load_substances,
    load_pending_substances,
    show_substance_info,
    approve_pending_substance,
    reject_pending_substance,
    find_substance,
    
)

substances = load_substances()
pending_substances = load_pending_substances()

def show_pending_substance(pending_substances):
    if not pending_substances:
        print("\nNo pending substances.")
        return 

    print("\nPENDING SUBSTANCES")
    print("-" * 40)
    
    for i, substance in enumerate(pending_substances, start=1):
        print(
            f"{i}. {substance['formula']} - "
            f"{substance['name']} "
            f"({substance['type']})"
            
            
        )


def admin_menu():
    while True:
        print("\n========================")
        print("ADMIN PANEL")
        print("========================")
        print("1. Show pending substances")
        print("2. Approve substance")
        print("3. Reject substance")
        print("4. Exit")

        choice = input("Choose option: ")

        if choice == "1":
            show_pending_substance(pending_substances)

        elif choice == "2":
            show_pending_substance(pending_substances)
            formula = input("Enter formula to approve: ").strip()
            substance = find_substance(formula, pending_substances)

            if substance is None:
                print("Pending substance not found.")
                continue

            show_substance_info(substance)

            confirmation = input("Approve this substance? (yes/no): ").strip().lower()

            if confirmation == "yes":
                approve_pending_substance(
                                 formula,
                                 substances,
                                pending_substances
                )
            else:
                print("Approval cancelled.")

        elif choice == "3":
            show_pending_substance(pending_substances)

            formula = input("Enter formula to reject: ").strip()

            substance = find_substance(formula, pending_substances)
            if substance is None:
                print("Pending substance not found. ")
                continue
            show_substance_info(substance)

            confirmation = input("Reject this substance? (yes/no): ").strip().lower()
            
            if confirmation == "yes":
                reject_pending_substance(
                    formula, 
                    pending_substances
                )
            else:
                print("Rejection cancelled.")

        elif choice == "4":
            print("Goodbye!")
            break

        else:
            print("Invalid option.")
            
admin_menu()

