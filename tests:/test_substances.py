from utils.substances import find_substance

def test_find_substances_by_formula():
    substances = [
        {"formula":"HCl", "name":"Hydrochloric acid"},
        {"formula": "NaCl", "name":"Sodium chloride"},
    ]
    result = find_substance("HCl", substances)
    assert result == {"formula":"HCl", "name":"Hydrochloric acid"}

def test_find_substances_by_formula():
    substances = [
        {"formula": "HCl", "name": "Hydrochloric acid"},
        {"formula": "NaCl", "name": "Sodium chloride"},
    ]
    result = find_substance("Sodium chloride", substances)
    assert result == {"formula":"NaCl", "name":"Sodium chloride"}
def test_find_substances_by_formula():
    substances = [
        {"formula": "HCl", "name": "Hydrochloric acid"},
        {"formula": "NaCl", "name": "Sodium chloride"},
    ]
    result = find_substance("hydrochloric acid", substances)
    assert result == {"formula":"HCl", "name":"Hydrochloric acid"}


def test_find_substances_by_formula():
    substances = [
        {"formula": "HCl", "name": "Hydrochloric acid"},
        {"formula": "NaCl", "name": "Sodium chloride"},
    ]   
    result = find_substance("H2SO4", substances)
    assert result is None