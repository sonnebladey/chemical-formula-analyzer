def show_history(history):
    if not history:
        print("History is empty.")
        return
    
    
    print("\n==========================")
    print("CALCULATION HISTORY")
    print("==========================")
    
    for index, result in enumerate(history, start=1):
        print(f"{index}. Formula: {result['formula']}")
        print(f"   Molar mass: {result['total_molar_mass']:.3f} g/mol")
        print()

def show_statistics(history):
    if not history:
        print("History is empty.")
        return 
    total_calculations = len(history)
    masses = [result["total_molar_mass"] for result in history]
    average_mass = sum(masses) / len(masses)

    heaviest = max(history, key = lambda result: result ["total_molar_mass"])
    lightest = min(history, key = lambda result: result ["total_molar_mass"])

    print("\n==========================")
    print("SESSION STATISTICS")
    print("==========================")
    
    print(f"Total calculations: {total_calculations}")
    print(f"Average molar mass: {average_mass:.3f} g/mol")
    print(
        f"Heaviest formula: {heaviest['formula']}"
        f"({heaviest['total_molar_mass']:.3f} g/mol)"
    )
    print(
        f"Lightest formula: {lightest['formula']}"
        f"({lightest['total_molar_mass']:.3f} g/mol)"
    )
