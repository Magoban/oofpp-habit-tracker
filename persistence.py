import json
from datetime import datetime, timedelta
from habit import Habit  # Import the Habit class from our first file

# Define the database (JSON file) name
DB_FILE = "habits.json"

def _create_predefined_habits() -> list[Habit]:
    """
    Creates the 5 predefined habits with 4 weeks of sample data.
    This is called only if no database file is found.
    """
    print("Generating predefined habit data...")
    habits = []
    now = datetime.now()

    # --- Habit 1: Practice Python (Daily, good streak) ---
    check_offs_1 = []
    # Create a 14-day streak ending yesterday
    for i in range(1, 15):
        day = now - timedelta(days=i)
        check_offs_1.append(day.isoformat())
    habits.append(Habit("Practice Python", "daily", check_offs=check_offs_1))

    # --- Habit 2: Go to the gym (Weekly, good streak) ---
    check_offs_2 = []
    # Create a 3-week streak ending last week
    for i in range(1, 4):
        day = now - timedelta(weeks=i, days=2) # Check-off on Friday of each week
        check_offs_2.append(day.isoformat())
    habits.append(Habit("Go to the gym", "weekly", check_offs=check_offs_2))

    # --- Habit 3: Drink 8 glasses of water (Daily, broken streak) ---
    check_offs_3 = []
    # Add check-offs for 4 weeks, but miss a few days to break streaks
    for i in range(1, 29):
        if i % 5 == 0: # Miss every 5th day
            continue
        day = now - timedelta(days=i)
        check_offs_3.append(day.isoformat())
    habits.append(Habit("Drink 8 glasses of water", "daily", check_offs=check_offs_3))

    # --- Habit 4: Water plants (Weekly, missed last week) ---
    check_offs_4 = []
    # Checked off 3 and 2 weeks ago, but not last week
    check_offs_4.append((now - timedelta(weeks=3)).isoformat())
    check_offs_4.append((now - timedelta(weeks=2)).isoformat())
    habits.append(Habit("Water plants", "weekly", check_offs=check_offs_4))

    # --- Habit 5: Read for 15 minutes (Daily, new habit) ---
    check_offs_5 = []
    # A new 2-day streak
    check_offs_5.append((now - timedelta(days=1)).isoformat())
    check_offs_5.append((now - timedelta(days=2)).isoformat())
    habits.append(Habit("Read for 15 minutes", "daily", check_offs=check_offs_5))

    return habits

def load_habits() -> list[Habit]:
    """
    Loads the list of habits from the JSON database file.
    If the file doesn't exist or is empty, creates predefined habits.
    """
    try:
        with open(DB_FILE, 'r') as f:
            data = json.load(f)
            # Handle empty file case
            if not data:
                raise FileNotFoundError
            # Convert list of dictionaries back into a list of Habit objects
            return [Habit.from_dict(h) for h in data]
    except (FileNotFoundError, json.JSONDecodeError):
        # If file not found OR file is empty/corrupted, create new one
        print("No valid database file found. Creating new one with predefined habits...")
        predefined_habits = _create_predefined_habits()
        save_habits(predefined_habits)
        return predefined_habits

def save_habits(habits: list[Habit]):
    """
    Saves the current list of Habit objects to the JSON database file.
    """
    # Convert list of Habit objects into a list of dictionaries
    data_to_save = [h.to_dict() for h in habits]
    with open(DB_FILE, 'w') as f:
        json.dump(data_to_save, f, indent=4)