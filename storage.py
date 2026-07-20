import json
from pathlib import Path
from habit import Habit

PROJECT_DIR = Path(__file__).parent
FILE_PATH = PROJECT_DIR / "habits.json"

class Storage:

    def save(self, habits):
        data = [habit.to_dict() for habit in habits]
        with open(FILE_PATH, "w") as file:
            json.dump(data, file, indent=4)

    def load(self):
        if not FILE_PATH.exists():
            return []
        try:
            with open(FILE_PATH, "r") as file:
                data = json.load(file)
        except json.JSONDecodeError:
            return []
        habits = []
        for habit_data in data:
            habits.append(Habit.from_dict(habit_data))
        return habits
