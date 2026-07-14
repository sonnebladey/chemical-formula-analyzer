from core.analyzer import ChemicalAnalyzer

def test_calculate_molar_mass_h2o():
    atomic_masses = {"H": 1.008, "O": 16.00}
    analyzer = ChemicalAnalyzer("H2O", atomic_masses)
    
    result = analyzer.calculate_molar_mass()
    assert round(result, 3) == 18.016


def test_calculate_molar_mass_nacl():
    atomic_masses = {"Na": 22.990, "Cl":35.45}
    analyzer = ChemicalAnalyzer("NaCl", atomic_masses)
    
    result = analyzer.calculate_molar_mass()
    assert round(result, 3) == 58.440
    
def test_get_detailed_info_h20():
    atomic_masses = {"H": 1.008, "O": 16.00}
    analyzer = ChemicalAnalyzer("H2O", atomic_masses)
    
    result = analyzer.get_detailed_info()
    assert ("H", 2, 1.008, 2.016) in result 
    assert ("O", 1, 16.00, 16.00) in result
    
def test_get_detailed_info_nacl():
    atomic_masses = {"Na":22.990, "Cl":35.45}
    analyzer = ChemicalAnalyzer("NaCl", atomic_masses)
    
    result = analyzer.get_detailed_info()
    assert ("Na", 1, 22.990, 22.990 ) in result
    assert ("Cl", 1, 35.45, 35.45 ) in result 
    
    
    
    
