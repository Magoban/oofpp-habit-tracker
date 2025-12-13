from habit import Habit
from typing import List

# --- Functional Programming Module ---
# All functions here are pure: they take data, process it, and return a result
# without changing any external state.

def get_all_habits(habits: List[Habit]) -> List[Habit]:
    """
    Returns the full list of habit objects.
    (This is a simple pass-through, but part of the required API).
    """
    return habits

def get_habits_by_periodicity(habits: List[Habit], periodicity: str) -> List[Habit]:
    """
    Filters the list for habits of a specific periodicity using filter and lambda.

    Args:
        habits (List[Habit]): The full list of habits.
        periodicity (str): The periodicity to filter by ('daily' or 'weekly').

    Returns:
        List[Habit]: A new list containing only matching habits.
    """
    # Use filter() to create an iterator of habits that match the periodicity
    filtered_iter = filter(lambda h: h.periodicity == periodicity, habits)
    # Return the iterator as a new list
    return list(filtered_iter)

def get_longest_streak_all(habits: List[Habit]) -> int:
    """
    Finds the highest *current* streak value among all habits using map and max.

    Args:
        habits (List[Habit]): The full list of habits.

    Returns:
        int: The highest streak value.
    """
    if not habits:
        return 0

    # Use map() to create an iterator of all current streak numbers
    streak_iter = map(lambda h: h.get_current_streak(), habits)
    # Return the maximum value from that iterator
    return max(streak_iter)

def get_current_streak_for_habit(habits: List[Habit], habit_name: str) -> int:
    """
    Finds the current streak for a single, specific habit by its name.

    Args:
        habits (List[Habit]): The full list of habits.
        habit_name (str): The name of the habit to find.

    Returns:
        int: The current streak of the found habit, or 0 if not found.
    """
    # Use filter() to find the habit
    # We compare in lowercase to make the search case-insensitive
    found_iter = filter(lambda h: h.name.lower() == habit_name.lower(), habits)

    # Convert iterator to a list
    found_list = list(found_iter)

    if found_list:
        # If the habit was found, return its streak
        return found_list[0].get_current_streak()
    else:
        # If no habit matched, return 0
        return 0

def get_longest_streak_for_periodicity(habits: List[Habit], periodicity: str) -> int:
    """
    Finds the longest *current* streak among all habits of a specific periodicity.
    (This is a combination of our other functions)

    Args:
        habits (List[Habit]): The full list of habits.
        periodicity (str): The periodicity to filter by ('daily' or 'weekly').

    Returns:
        int: The highest streak value for that periodicity.
    """
    # First, get only the habits with the matching periodicity
    periodic_habits = get_habits_by_periodicity(habits, periodicity)
    # Then, find the longest streak among that filtered list
    return get_longest_streak_all(periodic_habits)