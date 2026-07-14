A Python console application for analyzing chemical formulas, calculating molar mass, and displaying additional information about substances from a built-in database.
Project Overview
This project was created as a chemistry helper tool.
At the current stage, it can:
parse chemical formulas
calculate molar mass
show detailed element breakdown
save analysis history
search substances in a small chemical database
allow the user to add new substances to the database
The long-term goal of the project is to turn it into a more advanced chemistry assistant with:
a larger substance database
reaction and equation support
chemistry theory/reference features
problem-solving helpers for chemistry tasks
Features

1. Formula analysis
   The program accepts a chemical formula such as:
   H2O
   NaCl
   Ca(OH)2
   Al2(SO4)3
   and performs full analysis.
   For each formula, it:
   validates the formula
   parses elements and their counts
   calculates molar mass
   shows the contribution of each element to the total molar mass
2. Detailed molar mass calculation
   For every formula, the application prints:
   element symbol
   atom count
   atomic mass
   subtotal mass contribution
   Example output:
   Formula: H2O

## Element | Count | Atomic Mass | Total Mass

H | 2 | 1.008 | 2.016
O | 1 | 16.000 | 16.000

---

TOTAL MOLAR MASS: 18.016 g/mol 3. Substance database
The project contains a JSON-based database of substances such as:
acids
bases
salts
oxides
other common compounds
Each substance may include:
formula
name
type
description
safety information
basic properties
typical reactions
substances it reacts with
Example:
HCl
NaOH
CaCO3
H2S 4. Search by formula or name
The user can search the database using either:
chemical formula (HCl)
substance name (Hydrochloric acid)
If a substance is found, the program prints its information. 5. Add new substances
The user can add a new substance to the database from the console.
Before saving, the program validates the entered chemical formula to make sure it is chemically valid according to the parser rules. 6. History and JSON export
The program stores analysis results during the session and can save them into a JSON file.
It also supports:
viewing session history
viewing simple session statistics
Project Structure
Chemical Formula Analyzer/
│
├── core/
│ ├── **init**.py
│ ├── analyzer.py
│ └── parser.py
│
├── utils/
│ ├── **init**.py
│ ├── exceptions.py
│ ├── history.py
│ ├── storage.py
│ ├── substances.py
│ └── utils.py
│
├── data/
│ ├── elements.txt
│ └── substances.json
│
├── tests/
│ ├── test_analyzer.py
│ ├── test_parser.py
│ └── test_substances.py
│
├── main.py
├── pytest.ini
├── README.md
└── .gitignore
Main Modules
core/parser.py
Responsible for parsing chemical formulas and validating their structure.
Supports:
simple formulas (H2O, NaCl)
formulas with parentheses (Ca(OH)2, Al2(SO4)3)
Validation includes checks for:
empty formulas
formulas starting with a number
invalid characters
empty parentheses
unbalanced parentheses
invalid numeric indices like H02
core/analyzer.py
Contains the ChemicalAnalyzer class.
Responsibilities:
store parsed elements
calculate molar mass
generate detailed element-by-element breakdown
utils/substances.py
Handles work with the substance database.
Includes functions for:
loading substances from JSON
searching substances by formula or name
adding new substances
printing substance information
utils/history.py
Handles:
history display
simple statistics for the current session
utils/storage.py
Responsible for saving results/history into JSON files.
Menu Options
When you run the program, you will see a menu like this:

1. Analyze formula
2. Save history to JSON
3. Show history
4. Show statistics
5. Show substances
6. Add substance
7. Exit
   Example Usage
   Analyze a formula
   Input:
   Ca(OH)2
   Possible output:
   Formula: Ca(OH)2

## Element | Count | Atomic Mass | Total Mass

Ca | 1 | 40.078 | 40.078
O | 2 | 16.000 | 32.000
H | 2 | 1.008 | 2.016

---

TOTAL MOLAR MASS: 74.094 g/mol
If the substance is found in the database, the program will also show substance information.
Tests
The project includes automated tests written with pytest.
Covered areas:
formula parsing
formula validation
molar mass calculation
detailed analyzer output
substance search
To run tests:
pytest
If everything is correct, you should see output similar to:
15 passed
How to Run

1. Clone the repository
   git clone <your-repository-link>
   cd Chemical-Formula-Analyzer
2. Install pytest
   If pytest is not installed:
   pip install pytest
3. Run the application
   python main.py
4. Run tests
   pytest
   Current Version: V1
   Implemented in V1
   chemical formula parser
   molar mass calculation
   formula validation
   console menu
   history saving
   JSON export
   small substance database
   search by formula/name
   adding substances manually
   automated tests
   Planned Improvements (V2 / future versions)
   V2
   expand the substance database
   add more properties for substances
   add reaction patterns for acids, bases, salts, oxides
   improve substance search and filtering by type
   improve console output formatting
   V3
   reaction/equation helper
   balancing chemical equations
   oxidation state helper
   reaction prediction basics
   Future idea
   A larger chemistry assistant / learning app that could include:
   theory/reference cards for chemistry topics
   a task-solving helper
   AI-supported hints for chemistry problems
   interactive study mode for students
   Why I built this project
   I wanted to build something more useful than a simple molar mass calculator.
   The idea is to gradually turn this project into a chemistry assistant that combines:
   calculations
   substance reference information
   reaction guidance
   learning support for chemistry students
   This version is the first step: a working formula analyzer with a small substance database and room for future expansion.

## Version 2 Features

- Rich substance database
- Search by formula or name
- Search by substance type
- Oxidation states
- Properties and reaction patterns
- Main database validation
- User substance submissions
- Pending moderation system
- Separate admin panel
- Approve and reject submissions

## Project Structure

- `main.py` — user application
- `admin.py` — administrator moderation panel
- `data/substances.json` — approved substances
- `data/pending_substances.json` — user submissions awaiting review
- `utils/substances.py` — substance database logic
