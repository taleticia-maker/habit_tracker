from habit import Habit
from habit_manager import HabitManager
from storage import Storage

manager = HabitManager()

manager.add_habit(Habit("Ler", "30 min"))
manager.add_habit(Habit("Academia", "Treino"))

storage = Storage()

storage.save(manager.habits)

loaded = storage.load()

for habit in loaded:
    print(habit)