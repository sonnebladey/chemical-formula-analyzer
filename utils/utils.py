# dictionary from my database

from pathlib import Path


def elements_database():
    data = {}
    data_file = Path(__file__).parent.parent / "data" / "elements.txt"

    with open(data_file) as f:
        for line in f:
            el, mass = line.split()
            data[el] = float(mass)

        return data
