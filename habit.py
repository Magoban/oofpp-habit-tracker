import json
from datetime import datetime, timedelta

class Habit:
    """
    Represents a single habit, handling its data and streak logic.
    Uses Object-Oriented Programming (OOP) to encapsulate habit data.
    """
    def __init__(self, name: str, periodicity: str, creation_date: str = None, check_offs: list = None):
        """
        Initializes a Habit object.

        Args:
            name (str): The task description (e.g., "Practice Python").
            periodicity (str): The frequency ('daily' or 'weekly').
            creation_date (str, optional): The date the habit was created (ISO format).
                                         Defaults to current time if None.
            check_offs (list, optional): A list of ISO format timestamps when the habit was completed.
        """
        self.name = name

        if periodicity not in ['daily', 'weekly']:
            raise ValueError("Periodicity must be 'daily' or 'weekly'")
        self.periodicity = periodicity

        # Use provided creation date or set to now
        self.creation_date = creation_date or datetime.now().isoformat()

        # Use provided check_offs or start with an empty list
        self.check_offs = check_offs or []

    def check_off(self):
        """
        Adds a check-off timestamp for the current moment.
        """
        self.check_offs.append(datetime.now().isoformat())
        print(f"Checked off '{self.name}'!")

    def get_current_streak(self) -> int:
        """
        Calculates the current streak for the habit.
        This is the core streak logic.
        """
        if not self.check_offs:
            return 0  # No check-offs, no streak

        # Convert string timestamps to datetime objects and sort them
        sorted_check_offs = sorted([datetime.fromisoformat(ts) for ts in self.check_offs], reverse=True)

        now = datetime.now()
        current_streak = 0

        if self.periodicity == 'daily':
            period_delta = timedelta(days=1)
            # Find the start of "today"
            current_period_start = now.replace(hour=0, minute=0, second=0, microsecond=0)
        else:  # 'weekly'
            period_delta = timedelta(weeks=1)
            # Find the start of "this week" (Monday 00:00)
            current_period_start = now - timedelta(days=now.weekday())
            current_period_start = current_period_start.replace(hour=0, minute=0, second=0, microsecond=0)

        # --- Corrected Loop Logic ---

        # 1. Check if the *current* period (today/this week) has a check-off
        # We need to check from the start of the period until "now"
        if not any(current_period_start <= ts <= now for ts in sorted_check_offs):
            # If "today" or "this week" is NOT checked off...
            # ...the streak might have ended *yesterday* (or *last week*).
            # We must shift our starting point back one period.
            current_period_start = current_period_start - period_delta

        # 2. Loop backwards from the current_period_start (which is either today or yesterday)
        while True:
            # Check if there is *any* check-off within this period
            # (e.g., [Yesterday 00:00] <= check-off < [Today 00:00])
            if any(current_period_start <= ts < (current_period_start + period_delta) for ts in sorted_check_offs):
                # Found one! Increment streak.
                current_streak += 1
                # Move to the previous period to check again
                current_period_start = current_period_start - period_delta
            else:
                # No check-off found for this period. The streak is broken.
                break  # Exit the while loop

        return current_streak

    def __str__(self):
        """String representation for printing the habit."""
        return f"[Habit: {self.name} ({self.periodicity}), Current Streak: {self.get_current_streak()}]"

    def to_dict(self):
        """Converts the Habit object to a dictionary for JSON serialization."""
        return {
            "name": self.name,
            "periodicity": self.periodicity,
            "creation_date": self.creation_date,
            "check_offs": self.check_offs
        }

    @staticmethod
    def from_dict(data: dict):
        """Creates a Habit object from a dictionary (e.g., from JSON)."""
        return Habit(
            name=data.get("name"),
            periodicity=data.get("periodicity"),
            creation_date=data.get("creation_date"),
            check_offs=data.get("check_offs")
        )