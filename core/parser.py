import re
from utils.exceptions import InvalidFormulaError


def parse_formula(formula):
    if not formula:
        raise InvalidFormulaError("Formula cannot be empty.")
    if formula[0].isdigit():
        raise InvalidFormulaError("Formula cannot start with a number.")

    # if not matches the pattern
    if not re.fullmatch(r"[A-Za-z0-9()]+", formula):
        raise InvalidFormulaError("Invalid character in formula")

    if "()" in formula: 
        raise InvalidFormulaError("Empty parentheses are not allowed.")

    # Checking parehtheses balance
    balance = 0 
    for char in formula: 
        if char == "(":
            balance += 1
        elif char == ")":
            balance -= 1
        if balance < 0: 
            raise InvalidFormulaError(
            "Closing parenthesis appears before opening parenthesis."
         )
    if balance != 0:
        raise InvalidFormulaError("Parentheses are not balanced.")

    # Eror for cases as (Na)
    if ")" in formula: 
        for i in range (len(formula) - 1):
            if formula[i] == ")" and not formula[i + 1].isdigit():
                raise InvalidFormulaError(
                    "Closing parenthesis must be followed by a number."
                )
            if formula.endswith(")"):
                raise InvalidFormulaError(
                    "Closing parenthesis must be followed by a number."
                )

    # Check whether starts the formula with digit or not
    counts = re.findall(r"\d+", formula)
    for count in counts:
        if count.startswith("0"):
            raise InvalidFormulaError("Atom count cannot be zero or start with zero.")


    # Check formulas with parentheses
    pattern2 = r"\(([^)]+)\)(\d+)"
    matches2 = re.findall(pattern2, formula)

    if matches2:
        # Transform formulas with parentheses
        for inner, multiplier in matches2:
            result = {}
            multiplier = int(multiplier)
            inner_dict = parse_formula(inner)

            for key, value in inner_dict.items():
                result[key] = multiplier * value

            result_str = ""
            for key, value in result.items():
                if value > 1:
                    result_str += key + str(value)
                else:
                    result_str += key

            formula = formula.replace(f"({inner}){multiplier}", result_str)

        return parse_formula(formula)

    # Check formulas without parentheses
    pattern = r"([A-Z][a-z]?)(\d*)"
    matches = re.findall(pattern, formula)
    if not matches:
        raise InvalidFormulaError(f"Invalid formula structure: {formula}")

    parsed_formula = ""
    for element, index in matches:
        parsed_formula += element + index
    if parsed_formula != formula:
        raise InvalidFormulaError(f"Invalid formula structure {formula}")

    elements = {}

    for element, index in matches:
        # If no index exists, default value is 1
        if index == "":
            index = 1
        else:
            index = int(index)

        if element in elements:
            elements[element] += index
        else:
            elements[element] = index

    return elements
