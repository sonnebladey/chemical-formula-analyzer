from utils.substances import find_substance


def parse_reactants(user_input):
    cleaned_input = user_input.strip()

    if not cleaned_input:
        raise ValueError("Reactants cannot be empty.")
    reactants = cleaned_input.split("+")
    if len(reactants) != 2:
        raise ValueError("Enter exactly two reactants.")
    reactants = [reactant.strip() for reactant in reactants]
    if any(not reactant for reactant in reactants):
        raise ValueError("Both reactants must contain a formula.")
    return reactants 

def validate_reactants(reactants, substances):
    validated_reactants = []
    
    for reactant in reactants: 
        substance = find_substance(
            reactant,
            substances,
            
            
        )
        if substance is None:
            raise ValueError(f"No such reactant: {reactant}.")
        validated_reactants.append(substance)
        
    return validated_reactants

def predict_known_reaction(validated_reactants):
    first_reactant = validated_reactants[0]
    second_reactant = validated_reactants[1]
    reaction_patterns = first_reactant.get("reaction_patterns", {})
    known_reactions = reaction_patterns.get("with", {})
    second_formula = second_reactant.get("formula", "")
    product = known_reactions.get(second_formula)
    
  
    return product





















