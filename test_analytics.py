import unittest
from habit import Habit  # Import the Habit class
import analytics       # Import our analytics module

class TestAnalytics(unittest.TestCase):
    """
    Test suite for the functional analytics module from analytics.py.
    """

    def setUp(self):
        """
        This method runs before each test.
        We create a fixed list of Habit objects to test against.
        """
        # Create a predictable dataset for testing
        habit1 = Habit("Daily Habit", "daily", check_offs=[])
        habit1.get_current_streak = lambda: 5  # Mock the streak to be 5

        habit2 = Habit("Weekly Habit", "weekly", check_offs=[])
        habit2.get_current_streak = lambda: 10 # Mock the streak to be 10

        habit3 = Habit("Another Daily", "daily", check_offs=[])
        habit3.get_current_streak = lambda: 3  # Mock the streak to be 3

        self.habits = [habit1, habit2, habit3]

    def test_get_all_habits(self):
        """Test that it returns the complete list."""
        result = analytics.get_all_habits(self.habits)
        self.assertEqual(len(result), 3)
        self.assertEqual(result[0].name, "Daily Habit")

    def test_get_habits_by_periodicity(self):
        """Test the filter for 'daily' and 'weekly' habits."""
        daily_habits = analytics.get_habits_by_periodicity(self.habits, "daily")
        self.assertEqual(len(daily_habits), 2)
        self.assertEqual(daily_habits[0].name, "Daily Habit")
        self.assertEqual(daily_habits[1].name, "Another Daily")

        weekly_habits = analytics.get_habits_by_periodicity(self.habits, "weekly")
        self.assertEqual(len(weekly_habits), 1)
        self.assertEqual(weekly_habits[0].name, "Weekly Habit")

    def test_get_longest_streak_all(self):
        """Test that it finds the highest streak (10) from our sample data."""
        longest_streak = analytics.get_longest_streak_all(self.habits)
        self.assertEqual(longest_streak, 10)

    def test_get_current_streak_for_habit(self):
        """Test finding a streak for a specific habit by name."""
        # Test finding an existing habit (case-insensitive)
        streak = analytics.get_current_streak_for_habit(self.habits, "weekly habit")
        self.assertEqual(streak, 10)

        # Test finding a non-existent habit
        streak_nonexistent = analytics.get_current_streak_for_habit(self.habits, "Fake Habit")
        self.assertEqual(streak_nonexistent, 0)

    def test_get_longest_streak_for_periodicity(self):
        """Test finding the longest streak for a specific periodicity."""
        longest_daily = analytics.get_longest_streak_for_periodicity(self.habits, "daily")
        self.assertEqual(longest_daily, 5) # Longest daily streak is 5

        longest_weekly = analytics.get_longest_streak_for_periodicity(self.habits, "weekly")
        self.assertEqual(longest_weekly, 10) # Longest weekly streak is 10

if __name__ == '__main__':
    unittest.main()