# Chemical Formula Analyzer

A Python console application for analyzing chemical formulas, calculating molar mass, managing a substance database, and storing analysis history.

The project combines formula parsing, chemistry calculations, JSON-based data storage, database validation, automated testing, and a separate moderation workflow for user-submitted substances.

---

## Features

### Chemical Formula Analysis

The application accepts formulas such as:

- `H2O`
- `NaCl`
- `Ca(OH)2`
- `Al2(SO4)3`

For each formula, the program:

- validates its structure
- parses elements and atom counts
- calculates the total molar mass
- displays an element-by-element mass breakdown
- checks whether the substance exists in the database
- displays additional substance information when available

### Formula Validation

The parser detects invalid input, including:

- empty formulas
- formulas beginning with a number
- invalid characters
- empty parentheses
- unbalanced parentheses
- zero or incorrectly formatted indices
- invalid formula structure

Examples of rejected formulas:

```text
2H2O
H02
Ca(OH
H2O!
()
```

### Detailed Molar Mass Calculation

Example analysis for `H2O`:

```
Formula: H2O

Element | Count | Atomic Mass | Total Mass
------------------------------------------------
H       | 2     | 1.008       | 2.016
O       | 1     | 16.000      | 16.000

TOTAL MOLAR MASS: 18.016 g/mol
```

### Substance Database

The project contains a JSON-based database with information about common substances.

Substance records may include:

- formula
- name
- substance type
- description
- oxidation states
- physical or chemical properties
- safety information
- reaction patterns
- known reaction partners

Supported substance categories include acids, bases, salts, oxides, elements, and other common compounds.

### Substance Search

Users can search for substances by:

- chemical formula, such as `HCl`
- substance name, such as _Hydrochloric acid_
- substance type

Searches are case-insensitive where appropriate.

### User Substance Submissions

Users can submit new substances through the console application.

Before a submission is accepted, the program:

- validates the chemical formula
- checks the entered data
- stores the substance in `pending_substances.json`

Submitted substances are not added directly to the main database.

### Administrator Moderation Panel

The project includes a separate administrator application for reviewing pending submissions.

The administrator can:

- view pending substances
- inspect submission details
- approve a substance
- reject a substance

Approved substances are moved to the main database, while rejected submissions are removed from the pending list.

### Database Validation

The application validates the main substance database when it starts.

Validation helps detect:

- missing required fields
- invalid formulas
- duplicate entries
- incorrect data types
- malformed substance records

### History and Statistics

The program stores formula analyses during the session.

Users can:

- view analysis history
- save history to JSON
- view simple statistics
- inspect previously analyzed formulas

### Known Reaction Lookup

The reaction module can check whether a reaction between two validated substances is already described in the database.

This feature uses stored reaction patterns rather than attempting to predict unknown chemical reactions.

---

## Menu

The main application provides the following options:

1. Analyze formula
2. Save history to JSON
3. Show history
4. Show statistics
5. Find substance by formula or name
6. Add substance
7. Show substances by type
8. Exit

The administrator panel is launched separately through `admin.py`.

---

## Project Structure

```
Chemical Formula Analyzer/
│
├── core/
│   ├── __init__.py
│   ├── analyzer.py
│   ├── parser.py
│   └── reaction_predictor.py
│
├── data/
│   ├── __init__.py
│   ├── elements.txt
│   ├── substances.json
│   └── pending_substances.json
│
├── tests/
│   ├── test_analyzer.py
│   ├── test_parser.py
│   └── test_substances.py
│
├── utils/
│   ├── __init__.py
│   ├── constants.py
│   ├── decorators.py
│   ├── exceptions.py
│   ├── generators.py
│   ├── history.py
│   ├── storage.py
│   ├── substances.py
│   └── utils.py
│
├── admin.py
├── history.json
├── main.py
├── pytest.ini
├── README.md
├── result.json
├── statistics.py
└── .gitignore
```

---

## Main Modules

### `core/parser.py`

Responsible for parsing and validating chemical formulas.

Supports:

- simple formulas such as `H2O` and `NaCl`
- formulas with parentheses such as `Ca(OH)2`
- nested formula processing
- element and atom-count extraction
- structural formula validation

### `core/analyzer.py`

Contains the main formula-analysis logic.

Responsibilities include:

- storing parsed elements
- calculating molar mass
- generating a detailed mass breakdown
- preparing analysis results for display and storage

### `core/reaction_predictor.py`

Handles reaction-related input and database lookup.

Responsibilities include:

- parsing two reactants
- validating both reactants against the substance database
- finding reactions already stored in reaction patterns

It does not attempt to predict unknown reactions.

### `utils/substances.py`

Handles substance database operations, including:

- loading approved substances
- loading pending submissions
- searching by formula or name
- displaying substance information
- adding new submissions
- approving pending substances
- rejecting pending substances
- validating database records

### `utils/history.py`

Handles:

- displaying analysis history
- working with session records
- supporting history-related operations

### `utils/storage.py`

Responsible for saving analysis results and history to JSON files.

### `admin.py`

Provides the administrator moderation panel for pending substance submissions.

---

## Installation

### 1. Clone the repository

```bash
git clone <your-repository-link>
cd Chemical-Formula-Analyzer
```

### 2. Check the Python version

Python 3.10 or newer is recommended.

```bash
python3 --version
```

### 3. Install pytest

The main application uses the Python standard library. `pytest` is required for running the automated tests.

```bash
pip install pytest
```

---

## Running the Application

Start the main application:

```bash
python3 main.py
```

Start the administrator panel:

```bash
python3 admin.py
```

---

## Running Tests

Run all automated tests from the project root:

```bash
pytest
```

Current test result:

```
15 passed
```

The test suite covers:

- formula parsing
- formula validation
- molar mass calculation
- detailed analysis results
- substance search
- substance database operations

---

## Technologies

- Python
- JSON
- Regular expressions
- Object-oriented programming
- File handling
- Exception handling
- Modular architecture
- Pytest
- Git and GitHub

---

## Development Progress

### Version 1

- chemical formula parser
- molar mass calculation
- formula validation
- console menu
- history management
- JSON export
- initial substance database
- automated tests

### Version 2

- expanded substance database
- search by formula or name
- filtering substances by type
- oxidation-state data
- substance properties and reaction patterns
- automatic database validation
- user substance submissions
- pending moderation system
- separate administrator panel
- approval and rejection workflow
- known-reaction database lookup
- improved project architecture

---

## Possible Future Improvements

Development of the current version is complete. Possible future extensions could include:

- a graphical user interface
- a larger substance database
- additional automated tests
- chemical equation balancing
- more advanced reaction support
- database migration from JSON to SQL
- study and reference tools for chemistry students

These features are outside the scope of the current release.

---

## What I Learned

While developing this project, I practiced:

- designing a multi-module Python application
- separating application logic into focused functions and modules
- parsing structured text with regular expressions and recursion
- working with JSON files as persistent storage
- validating user input and database records
- creating custom exception-handling workflows
- writing automated tests with pytest
- building separate user and administrator interfaces
- managing project versions with Git and GitHub
- improving an existing project through multiple development stages

---

## Project Status

**Completed and stable.**

The current release provides formula analysis, molar-mass calculation, substance database management, history and statistics, database validation, user submissions, administrator moderation, and known-reaction lookup.

All automated tests currently pass.
