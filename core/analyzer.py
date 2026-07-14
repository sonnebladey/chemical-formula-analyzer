from core.parser import parse_formula
from utils.exceptions import UnknownElementError
from utils.generators import element_generator

class ChemicalAnalyzer:

    def __init__(self, formula, atomic_masses):

        self.formula = formula
        self.elements = parse_formula(formula)
        self.atomic_masses = atomic_masses
        self.validate_elements()

    def calculate_molar_mass(self):

        total = 0

        for el, count in element_generator(self.elements):
            total += self.atomic_masses[el] * count
        return total

    def get_detailed_info(self):

        return [
            (el, count, self.atomic_masses[el], count * self.atomic_masses[el])
            for el, count in element_generator(self.elements)
        ]
        
    def validate_elements(self):
        for el in self.elements:
            if el not in self.atomic_masses:
                raise UnknownElementError(el)
