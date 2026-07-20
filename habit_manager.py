from habit import Habit

class HabitManager:

    def __init__(self):
        self.habits = []

    def add_habit(self, habit):
        if self.find_habit(habit.name) is not None:
            return False
        self.habits.append(habit)
        return True

    def find_habit(self, name):
        name = name.strip().lower()
        for habit in self.habits:
            if habit.name.strip().lower() == name:
                return habit
        return None

    def list_habits(self):
        active_habits = []
        inactive_habits = []
        for habit in self.habits:
            if habit.active:
                active_habits.append(habit)
            else:
                inactive_habits.append(habit)
        return active_habits, inactive_habits

    def update_habit(self, name, new_name, description):
        habit = self.find_habit(name)
        if habit is None:
            return False
        habit.update(new_name, description)
        return True

    def complete_habit(self, name):
        habit = self.find_habit(name)
        if habit is None:
            return False
        habit.update_progress()
        return True
    
    def deactivate_habit(self, name):
        habit = self.find_habit(name)
        if habit is None:
            return False
        habit.deactivate()
        return True

    def reactivate_habit(self, name):
        habit = self.find_habit(name)
        if habit is None:
            return False
        habit.reactivate()
        return True

    def delete_habit(self, name):
        habit = self.find_habit(name)
        if habit is None:
            return False
        self.habits.remove(habit)
        return True