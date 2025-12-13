# Import our other modules
# These imports will work in Colab if you've run the other cells first
import persistence
import analytics
from habit import Habit
from typing import List

def _prompt_for_habit_name(habits: List[Habit]) -> str:
    """Helper function to show a numbered list of habits and get a valid choice."""
    if not habits:
        print("No habits are currently being tracked.")
        return None

    print("\n--- Your Habits ---")
    for i, habit in enumerate(habits):
        print(f"{i+1}. {habit.name} ({habit.periodicity})")

    while True:
        try:
            choice_str = input("Enter the number of the habit: ")
            choice_idx = int(choice_str) - 1
            if 0 <= choice_idx < len(habits):
                return habits[choice_idx].name
            else:
                print(f"Invalid choice. Please enter a number between 1 and {len(habits)}.")
        except ValueError:
            print("Invalid input. Please enter a number.")

def cli_create_habit(habits: List[Habit]) -> List[Habit]:
    """Handles the CLI flow for creating a new habit."""
    print("\n--- Create New Habit ---")
    name = input("Enter habit name (e.g., 'Practice Python'): ")

    periodicity = ""
    while periodicity not in ['daily', 'weekly']:
        periodicity = input("Enter periodicity ('daily' or 'weekly'): ").lower()
        if periodicity not in ['daily', 'weekly']:
            print("Invalid input. Please enter 'daily' or 'weekly'.")

    # Create the new habit object
    new_habit = Habit(name, periodicity)
    # Add it to our list
    habits.append(new_habit)
    print(f"Successfully created new {periodicity} habit: '{name}'")
    return habits

def cli_check_off_habit(habits: List[Habit]) -> List[Habit]:
    """Handles the CLI flow for checking off a habit."""
    print("\n--- Check-Off Habit ---")
    habit_name = _prompt_for_habit_name(habits)

    if habit_name:
        # Find the habit object and call its check_off method
        for habit in habits:
            if habit.name == habit_name:
                habit.check_off()
                print(f"New current streak: {habit.get_current_streak()} period(s)")
                break
    return habits

def cli_delete_habit(habits: List[Habit]) -> List[Habit]:
    """Handles the CLI flow for deleting a habit."""
    print("\n--- Delete Habit ---")
    habit_name_to_delete = _prompt_for_habit_name(habits)

    if habit_name_to_delete:
        # We use a list comprehension (functional style!) to create a new list
        # containing all habits *except* the one to be deleted.
        original_count = len(habits)
        habits = [h for h in habits if h.name != habit_name_to_delete]

        if len(habits) < original_count:
            print(f"Successfully deleted habit: '{habit_name_to_delete}'")
        else:
            print("Error: Habit not found (this should not happen).")

    return habits

def cli_run_analytics(habits: List[Habit]):
    """Handles the CLI flow for the analytics sub-menu."""
    print("\n--- Run Analytics ---")
    while True:
        print("\nAnalytics Menu:")
        print("1. Show all habits and streaks")
        print("2. Show habits by periodicity (daily/weekly)")
        print("3. Show longest streak of all habits")
        print("4. Show longest streak for a specific habit")
        print("5. Return to main menu")

        choice = input("Choose an option (1-5): ")

        if choice == '1':
            print("\n--- All Habits ---")
            all_habits = analytics.get_all_habits(habits)
            if not all_habits:
                print("No habits to show.")
            for habit in all_habits:
                print(habit) # Uses the __str__ method from the Habit class

        elif choice == '2':
            period = input("Enter periodicity ('daily' or 'weekly'): ").lower()
            if period in ['daily', 'weekly']:
                periodic_habits = analytics.get_habits_by_periodicity(habits, period)
                print(f"\n--- {period.capitalize()} Habits ---")
                if not periodic_habits:
                    print(f"No {period} habits found.")
                for habit in periodic_habits:
                    print(habit)
            else:
                print("Invalid periodicity.")

        elif choice == '3':
            longest_streak = analytics.get_longest_streak_all(habits)
            print(f"\nYour longest current streak (all habits) is: {longest_streak} period(s)")

        elif choice == '4':
            habit_name = _prompt_for_habit_name(habits)
            if habit_name:
                streak = analytics.get_current_streak_for_habit(habits, habit_name)
                print(f"\nThe current streak for '{habit_name}' is: {streak} period(s)")

        elif choice == '5':
            break # Exit analytics sub-menu

        else:
            print("Invalid choice. Please enter a number between 1 and 5.")

def main():
    """
    The main entry point for the Habit Tracker CLI application.
    """
    print("--- Welcome to the Habit Tracker ---")
    # Load all habits from the database file
    # This will also create predefined habits if the file is missing
    habits = persistence.load_habits()

    while True:
        print("\nMain Menu:")
        print("1. Create a new habit")
        print("2. Check-off a habit")
        print("3. Run analytics")
        print("4. Delete a habit")
        print("5. Exit")

        choice = input("Choose an option (1-5): ")

        if choice == '1':
            habits = cli_create_habit(habits)
            persistence.save_habits(habits) # Save changes

        elif choice == '2':
            habits = cli_check_off_habit(habits)
            persistence.save_habits(habits) # Save changes

        elif choice == '3':
            cli_run_analytics(habits) # Analytics doesn't change data, no save needed

        elif choice == '4':
            habits = cli_delete_habit(habits)
            persistence.save_habits(habits) # Save changes

        elif choice == '5':
            print("Goodbye! Your habits have been saved.")
            break # Exit main loop

        else:
            print("Invalid choice. Please enter a number between 1 and 5.")

if __name__ == "__main__":
    main()