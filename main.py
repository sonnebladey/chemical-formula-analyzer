from core.analyzer import ChemicalAnalyzer
from utils.utils import elements_database
from utils.storage import save_result 
from utils.history import show_history, show_statistics
from utils.substances import (
    load_substances,
    show_substance_info,
    find_substance,
    find_substance_by_type,
    show_subtance_list,
    validate_substance_database, 
    load_pending_substances,
    submit_pending_substance,
    
    
)
from utils.constants import ALLOWED_TYPES


atomic_masses = elements_database()
substances = load_substances()
pending_substances = load_pending_substances()


database_errors = validate_substance_database(substances)
if database_errors:
    print("\nDATABASE VALIDATION ERRORS: ")
    print("-" * 40)
    
    for error in database_errors:
        print("-", error)
        
    print("-" * 40)
else:
    print("Substances database validates successfully.")


def analyze_formula_session(formula, atomic_masses, substances): 
    analyzer = ChemicalAnalyzer(formula, atomic_masses)

    print("\n==========================")
    print("CHEMICAL FORMULA ANALYZER")
    print("==========================")

    print(f"\nFormula: {formula}\n")

    print("Element | Count | Atomic Mass | Total Mass")
    print("-" * 45)

    detailed_info = analyzer.get_detailed_info()

    # sorts info by total mass
    sorted_info = sorted(detailed_info, key=lambda x: x[3], reverse=True)

    unique_elements = sorted(analyzer.elements.keys())
    total_mass = analyzer.calculate_molar_mass()

    # prepares all the info for json file

    last_result = {
                    "formula": formula,
                    "unique_elements": unique_elements,
                    "elements": [],
                    "total_molar_mass": total_mass,
                }

    print("\nUNIQUE ELEMENTS:")
    print(", ".join(unique_elements))

    for el, count, mass, subtotal in sorted_info:

        print(f"{el:7} | {count:<5} | {mass:<11.3f} | {subtotal:.3f}")

        # appends elements info into json file
        last_result["elements"].append(
                        {
                            "element": el,
                            "count": count,
                            "atomic_mass": mass,
                            "total_mass": subtotal,
                        }
                    )
    print("-" * 45)

    print(f"\nTOTAL MOLAR MASS: {total_mass:.3f} g/mol")

    substance = find_substance(formula, substances)

    if substance is not None:
        show_substance_info(substance)
    else:
        print("\nThis formula is valid, but it is not in the substance database yet.")

    return last_result

def add_substances_session(substances, pending_substances, atomic_masses): 
    formula = input("Enter please a formula: ")
    try:
        ChemicalAnalyzer(formula, atomic_masses)
    except Exception as e: 
        print("Invalid formula:", e)
        return

    existing = find_substance(formula, substances)
    if existing is not None: 
        print("This substance already exists in the database.")
        return
    
    pending_existing = find_substance(
        formula, 
        pending_substances
    )
    if pending_existing is not None:
        print(
            "This substance has already been submitted "
            "and is waiting for review."
        )
        return

    name = input ("Enter substance name: ")
    print("\nAvailable substance types:")
    print("-" * 30)
    for i, allowed_type in enumerate(ALLOWED_TYPES, start=1):
       print(f"{i}. {allowed_type}")

    print("-" * 30)
    substance_type = input("Enter type: ").strip().lower()
    if substance_type not in ALLOWED_TYPES:
        print("Invalid substance type.")
        print("Allowed types are:")
        for allowed_type in ALLOWED_TYPES:
            print("-", allowed_type)
        return 

    description = input("Enter a description: ")
    safety = input("Enter safety info: ")

    new_substance = {
            "formula": formula, 
            "name": name, 
            "type": substance_type,
            "description": description, 
            "safety": safety
    }

    add_properties = input("Do you want to add properties? (yes/no): ").strip().lower()
    if add_properties == "yes":
        properties = {}
        state = input("State (or press Enter to skipp): ").strip()
        if state:
            properties["state"] = state

        solubility = input("Solubility (or press Enter to skipp): ").strip()
        if solubility:
            properties["solubility"] = solubility

        strength = input("Strength (or press Enter to skipp): ").strip()
        if strength:
            properties["strength"] = strength 

        appearance = input("Appearance (or press Enter to skipp): ").strip()
        if appearance:
            properties["appearance"] = appearance

        substance_class = input("Substance class (or press Enter to skipp): ").strip()
        if substance_class:
            properties["substance_class"] = substance_class

        if properties:
            new_substance["properties"] = properties

    add_oxidation = input("Do you want to add oxidation states? (yes/no): ").strip().lower()
    if add_oxidation == "yes":
        oxidation_states = {}

        while True: 
            element = input("Element symbol (or press Enter to finish): ").strip()
            if not element: 
                break
            state = input(f"Oxidation states for {element}: ").strip()
            oxidation_states[element] = state

        if oxidation_states:
            new_substance["oxidation_states"] = oxidation_states

    submitted = submit_pending_substance(
        pending_substances,
        new_substance
    )
    if submitted:
        print(
            "Substance submitted successfully and is waiting for review."
        )


def main():
    last_result = None
    history = []

    while True:
        print("\n1. Analyze formula")
        print("2. Save history to JSON")
        print("3. Show history")
        print("4. Show statistics")
        print("5. Find substances by formula or name")
        print("6. Add substance")
        print("7. Show substance by type")
        print("8. Exit")

        choice = input("Choose option: ")

        if choice == "1":

            formula = input("Enter formula: ")
            try:
                last_result = analyze_formula_session(formula, atomic_masses, substances)
                history.append(last_result)

            except Exception as e:

                print("Error:", e)

        elif choice == "2":
            if not history: 
                print("History is empty. Analyze a formula first")
            else:
                save_result(history, "history.json")
                print("History saved to history.json")

        elif choice == "3":
            show_history(history)

        elif choice == "4":
            show_statistics(history)

        elif choice == "5":
            query = input("Enter please a formula or name: ")
            substance = find_substance(query, substances)

            if substance is None: 
                print("Substance not in database")
            else: 
                show_substance_info(substance)

        elif choice == "6": 
            add_substances_session(substances, pending_substances, atomic_masses)
            
        elif choice == "7":
            print("\nAvailable substance types:")
            print("-" * 30)

            for i, allowed_type in enumerate(ALLOWED_TYPES, start=1):
              print(f"{i}. {allowed_type}")

            print("-" * 30)
            substance_type = input("Enter substance's type: ").lower().strip()
            results = find_substance_by_type(substance_type, substances)
            show_subtance_list(results)

        elif choice == "8":
            print("Goodbye!")
            break

        else:

            print("Invalid option")


main()
