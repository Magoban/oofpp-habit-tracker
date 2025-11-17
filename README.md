# Habit Tracking App (DLBDSOOFPP01 Portfolio)

This project is the Python backend for a CLI-based habit tracking application, created for the IU course "Object Oriented and Functional Programming with Python" (DLBDSOOFPP01).
The application allows users to create, manage, check-off, and analyze daily and weekly habits to build and maintain streaks.

## Core Concepts
This project is built on a layered architecture to demonstrate separation of concerns:
* Data Model (OOP): The core Habit class is built using Object-Oriented Programming principles to encapsulate habit data and logic.
* Persistence Layer: Habit data is saved and loaded from a habits.json file.
* Analytics Layer: All analysis functions (e.g., finding streaks, filtering by period) are written using Python's Functional Programming paradigm, primarily using map and filter.
* Presentation Layer: A simple Command Line Interface (CLI) allows the user to interact with the application.

## Features
* Create new habits (daily or weekly).
* Check-off habits to log completion.
* Automatic calculation of current habit streaks.
* Data persistence (saves your habits between sessions).
* Functional analytics module to:
  * List all habits.
  * Filter habits by periodicity (daily/weekly).
  * Find the longest streak of all habits.
  * Find the streak for a specific habit.
* A complete unit test suite using unittest to ensure all core logic is correct.

## Installation
This project is built with standard Python 3.7+ libraries.

1. ### Clone the Repository:
```Python
git clone https://github.com/Magoban/oofpp-habit-tracker
cd oofpp-habit-tracker
```

2. ### Set up a Virtual Environment (Recommended):
```python
python -m venv venv
source venv/bin/activate  # On Windows, use: venv\Scripts\activate
```

3. ### No Installation Required:
The application uses only built-in Python libraries (json, datetime, unittest). No requirements.txt is needed.

## Usage

### Running the Application
To start the main CLI application, run the main.py file:
```python
python main.py
```

This will launch the interactive main menu. On the first run, a habits.json file will be automatically created with 5 predefined habits and 4 weeks of sample data.

### Running the Tests
This project uses Python's built-in unittest framework. To run the complete test suite, navigate to the project's root directory in your terminal and run:
```python
python -m unittest discover
```

This will automatically find and run all tests in test_habit.py and test_analytics.py. You should see an OK message confirming all tests passed.


Create initial README

