from core.parser import parse_formula
from utils.exceptions import InvalidFormulaError

def test_simple_formula():
    assert parse_formula("H2O") == {"H": 2, "O": 1}

def test_formula_with_parentheses():
    assert parse_formula("Ca(OH)2") == {"Ca": 1, "O": 2, "H": 2}

def test_complex_formula():
    assert parse_formula("Al2(SO4)3") == {"Al": 2, "S": 3, "O": 12}
def test_sodium_chloride():
    assert parse_formula("NaCl") == {"Na": 1, "Cl": 1}

def test_empty_formula():
    try:
        parse_formula("")
        assert False
    except InvalidFormulaError:
        assert True

def test_formula_starts_with_number():
    try: 
        parse_formula("2H2O")
        assert False
    except InvalidFormulaError:
        assert True

def test_invalid_count_zero():
    try: 
        parse_formula("H02")
        assert False
    except InvalidFormulaError:
        assert True

def test_empty_parentheses():
    try:
        parse_formula("Na()")
        assert False
    except InvalidFormulaError:
        assert True 


def test_unclosed_paretheses():
    try: 
        parse_formula("Ca(OH")
        assert False
    except InvalidFormulaError:
        assert True


def test_invalid_character():
    try: 
        parse_formula("NaCl!")
        assert False
    except InvalidFormulaError:
        assert True 
