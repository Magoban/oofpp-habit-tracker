import unittest
from datetime import datetime, timedelta
from habit import Habit  # Import the class we want to test

class TestHabit(unittest.TestCase):
    """
    Test suite for the Habit class from habit.py.
    This fulfills the unit test requirement from the assignment brief.
    """

    def setUp(self):
        """
        This method is run before each test.
        We use it to get a consistent "now" timestamp for testing.
        """
        self.now = datetime.now()

    def test_habit_creation(self):
        """Test that a habit is created with the correct default values."""
        habit = Habit("Test Habit", "daily")
        self.assertEqual(habit.name, "Test Habit")
        self.assertEqual(habit.periodicity, "daily")
        self.assertEqual(habit.check_offs, [])
        # Test creation_date is set
        self.assertIsNotNone(habit.creation_date)

    def test_check_off(self):
        """Test that checking off a habit adds one timestamp."""
        habit = Habit("Test Check-off", "daily")
        self.assertEqual(len(habit.check_offs), 0)
        habit.check_off()
        self.assertEqual(len(habit.check_offs), 1)

    def test_to_dict_and_from_dict(self):
        """Test the serialization and deserialization methods."""
        data = {
            "name": "Test Dict",
            "periodicity": "weekly",
            "creation_date": self.now.isoformat(),
            "check_offs": [self.now.isoformat()]
        }
        habit = Habit.from_dict(data)
        # Test that from_dict works
        self.assertEqual(habit.name, "Test Dict")
        self.assertEqual(habit.check_offs[0], self.now.isoformat())
        # Test that to_dict works
        self.assertEqual(habit.to_dict(), data)

    # --- DAILY STREAK TESTS ---

    def test_daily_streak_simple(self):
        """Test a simple, unbroken daily streak."""
        # Check-offs from yesterday and the day before
        c1 = (self.now - timedelta(days=1)).isoformat()
        c2 = (self.now - timedelta(days=2)).isoformat()
        habit = Habit("Daily Streak", "daily", check_offs=[c1, c2])
        # Current streak should be 2 (yesterday + day before)
        self.assertEqual(habit.get_current_streak(), 2)

    def test_daily_streak_includes_today(self):
        """Test that a check-off today is included in the streak."""
        c0 = self.now.isoformat() # Today
        c1 = (self.now - timedelta(days=1)).isoformat() # Yesterday
        habit = Habit("Daily Streak Today", "daily", check_offs=[c0, c1])
        # Current streak should be 2 (today + yesterday)
        self.assertEqual(habit.get_current_streak(), 2)

    def test_daily_streak_broken(self):
        """Test that a missed day breaks the streak."""
        # Checked off yesterday, but missed the day before
        c1 = (self.now - timedelta(days=1)).isoformat()
        c3 = (self.now - timedelta(days=3)).isoformat()
        habit = Habit("Daily Broken", "daily", check_offs=[c1, c3])
        # Current streak should only be 1 (just yesterday)
        self.assertEqual(habit.get_current_streak(), 1)

    def test_daily_streak_no_checkoffs(self):
        """Test that a habit with no check-offs has a streak of 0."""
        habit = Habit("Empty Daily", "daily")
        self.assertEqual(habit.get_current_streak(), 0)

    # --- WEEKLY STREAK TESTS ---

    def test_weekly_streak_simple(self):
        """Test a simple, unbroken weekly streak."""
        # Check-offs from last week and the week before
        c1 = (self.now - timedelta(weeks=1)).isoformat()
        c2 = (self.now - timedelta(weeks=2)).isoformat()
        habit = Habit("Weekly Streak", "weekly", check_offs=[c1, c2])
        # Current streak should be 2
        self.assertEqual(habit.get_current_streak(), 2)

    def test_weekly_streak_includes_this_week(self):
        """Test that a check-off this week is included."""
        c0 = self.now.isoformat() # This week
        c1 = (self.now - timedelta(weeks=1)).isoformat() # Last week
        habit = Habit("Weekly Streak Today", "weekly", check_offs=[c0, c1])
        # Current streak should be 2
        self.assertEqual(habit.get_current_streak(), 2)

    def test_weekly_streak_broken(self):
        """Test that a missed week breaks the streak."""
        # Checked off last week, but missed the week before
        c1 = (self.now - timedelta(weeks=1)).isoformat()
        c3 = (self.now - timedelta(weeks=3)).isoformat()
        habit = Habit("Weekly Broken", "weekly", check_offs=[c1, c3])
        # Current streak should only be 1
        self.assertEqual(habit.get_current_streak(), 1)

    def test_weekly_streak_multiple_checkoffs_in_period(self):
        """Test that multiple check-offs in one week only count as one."""
        # --- Corrected Test Data (Final) ---
        # We need to create timestamps that are *actually* in the last two periods.

        # Get today (which is a Monday, weekday() == 0)
        today = self.now

        # Check-off 1: "Last week" (e.g., last Friday)
        # (today's weekday + 3 days ago = last Friday)
        c1 = (today - timedelta(days=today.weekday() + 3)).isoformat()

        # Check-off 2: "Last week" (e.g., last Saturday)
        # (today's weekday + 2 days ago = last Saturday)
        c2 = (today - timedelta(days=today.weekday() + 2)).isoformat()

        # Check-off 3: "The week before last" (e.g., the Friday before that)
        c3 = (today - timedelta(weeks=1, days=today.weekday() + 3)).isoformat()

        habit = Habit("Weekly Multi-check", "weekly", check_offs=[c1, c2, c3])

        # Streak should be 2 ("last week" + "week before last"), not 3
        # The code will start counting from "last week" (finds c1, c2) -> counts 1
        # Then check "week before last" (finds c3) -> counts 2
        # Then check "3 weeks ago" (finds nothing) -> breaks
        self.assertEqual(habit.get_current_streak(), 2)
if __name__ == '__main__':
    unittest.main()