import json 
from pathlib import Path
from utils.constants import ALLOWED_TYPES


def load_substances():
    data_file = Path(__file__).parent.parent / "data" / "substances.json"
    try:
        with open(data_file, "r") as f: 
            return json.load(f)
    except FileNotFoundError:
        print("substances.json not found. Starting with an empty database.")
        return []
    except json.JSONDecodeError:
        print("Error: substances.json is broken or has invalid JSON.")
        return[]


def find_substance_by_formula(formula, substances):
    for substance in substances: 
        if substance["formula"] == formula: 
            return substance
    
    return None

def save_subtances(substances):
    data_file = Path(__file__).parent.parent /"data"/ "substances.json"       
    
    with open(data_file, "w") as f: 
        json.dump(substances, f, indent=4)


def add_substance(substances, substance): 
    if not isinstance(substance, dict):
        print("Error: substance must be a dictionary.")
        return
    substances.append(substance)
    save_subtances(substances)


def show_substance_info(substance):
    print("\n==========================")
    print("SUBSTANCE INFORMATION")
    print("==========================")
    print("Formula:", substance["formula"])
    print("Name:", substance["name"])
    print("Type:", substance["type"])
    print("Description:", substance["description"])
    print("Safety:", substance["safety"])

    if "properties" in substance:
        print("\nProperties:")
        for key, value in substance["properties"].items():
            print(f" - {key}: {value}")

    if "oxidation_states" in substance:
        print("\nOxidation states:")
        for element, state in substance["oxidation_states"].items():
            print(f" - {element}: {state}")

    if "related_acid" in substance:
        print("\nRelated acid:", substance["related_acid"])

    if "related_oxide" in substance:
        print("\nRelated oxide:", substance["related_oxide"])

    if "reaction_patterns" in substance:
        print("\nReaction patterns:")
        for reaction_type, description in substance["reaction_patterns"].items():
            print(f" - {reaction_type}: {description}")

    if "example_reactions" in substance:
        print("\nExample reactions:")
        for reaction_type, reactions in substance["example_reactions"].items():
            print(f" {reaction_type}:")
            for reaction in reactions:
                print(f"   - {reaction}")

    if "special_cases" in substance:
        print("\nSpecial cases:")
        for key, value in substance["special_cases"].items():
            if isinstance(value, list):
                print(f" - {key}:")
                for item in value:
                    print(f"   - {item}")
            else:
                print(f" - {key}: {value}")


def find_substance(query, substances):
    query = query.lower().strip()

    for substance in substances:
        if not isinstance(substance, dict):
            print("Broken database item:", substance)
            continue

        if substance["formula"].lower() == query:
            return substance
        if substance["name"].lower() == query:
            return substance

    return None

def find_substance_by_type(substance_type, substances):
    result = []
    substance_type = substance_type.lower().strip()
    
    for substance in substances:
        if substance.get("type", "").lower() == substance_type:
            result.append(substance)
            
    return result

def show_subtance_list(substances):
    if not substances: 
        print("No substance found.")
        return
    
    print("\nFOUND SUBSTANCES:")
    print("-" * 40)
    for substance in substances:
        print(f"{substance['formula']} - {substance['name']} ({substance['type']})")

def show_available_types():
    print("\nAvailable substance types: ")
    print("-" * 35)
    
    for substance_type in sorted(ALLOWED_TYPES):
        print(f" -{substance_type}")        


def validate_substance_database(substances):
    required_fields = [
        "formula", 
        "name", 
        "type", 
        "description", 
        "safety"
    ]

    errors = []
    if not isinstance(substances, list):
        return("Database root must be list.")

    for index, substance in enumerate(substances):
        if not isinstance(substance, dict):
            errors.append(
                f"Item {index} is not a dictionary: {substance}"
            )
            continue
        for field in required_fields:
            if field not in substance:
                errors.append(
                    f"Item {index} is missign field '{field} ."
                    
                )
            elif not substance[field]:
                errors.append(
                    f"Item {index} has an empty field '{field} ."
                )
        substance_type = substance.get("type")
        if substance_type not in ALLOWED_TYPES:
            errors.append(f"Item {index} has invalid type '{substance_type}'.")
    return errors

def load_pending_substances():
    data_file = (
        Path(__file__).parent.parent
        /"data"
        /"pending_substances.json"
            
    )
    try:
        with open(data_file, "r", encoding = "utf-8") as file:
            return json.load(file)
            
    except FileNotFoundError:
        return[]
        
    except json.JSONDecodeError:
        print(
            "Error: pending_substances.json contains invalid JSON."
        )
        return[]

def save_pending_substances(pending_substances):
    data_file = (
        Path(__file__).parent.parent 
        /"data"
        /"pending_substances.json"
    )
    
    with open(data_file, "w", encoding="utf-8") as file:
        json.dump(
            pending_substances,
            file, 
            indent=4, 
            ensure_ascii=False,
        )

def submit_pending_substance(pending_substances, substance):
    if not isinstance(substance, dict):
        print("Error: submitted substance must be a dictionary. ")
        return False
    
    pending_substances.append(substance)
    save_pending_substances(pending_substances)
    return True

def submit_predicted_substance(formula, reaction, substances, pending_substances,):
    formula = formula.strip()

    existing_substance = find_substance(
        formula, substances
    )
    if existing_substance is not None:
        return "exists"

    existing_pending = find_substance(
        formula, 
        pending_substances
    )

    if existing_pending is not None:
        return "pending"

    predicted_substance = {
        "formula":formula, 
        "name": "Unknown",
        "type": "unclassified", 
        "description": (
            f"Automatically predicted from reaction: {reaction}"
        ),
        "safety":"Unknown",
        "source":"reaction_prediction", 
        "reaction":reaction,
        "needs_review":True, 
        
        
    }
    submitted = submit_pending_substance(
        pending_substances,
        predicted_substance,
        
    )

    if not submitted:
        return "error"

    return "submitted"

def approve_pending_substance(formula, substances, pending_substances):
    pending_substance = find_substance(
        formula, 
        pending_substances
    )
    
    if pending_substance is None:
        print("Pending substance is not found.")
        return False

    existing = find_substance(
        formula, 
        substances   
    )
    
    if existing is not None:
        print("This substance is already in database.")
        return False
    
    substances.append(pending_substance)
    save_subtances(substances)

    pending_substances.remove(pending_substance)
    save_pending_substances(pending_substances)
    
    print("Substance is approved and added to the main database.")
    return True

def reject_pending_substance(formula, pending_substances):
    pending_substance = find_substance(
        formula, 
        pending_substances
    )

    if pending_substance is None:
        print("Pending substance is not found.")
        return False

    pending_substances.remove(pending_substance)
    save_pending_substances(pending_substances)

    print("Substance was rejected and removed from pending submissions.")
    return True
