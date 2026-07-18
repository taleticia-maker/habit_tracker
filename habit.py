from datetime import date

class Habit:
    def __init__(self, name, description):
        self.name = name
        self.description = description
        self.creation_date = date.today()
        self.active = True
        self.history = {}

     def deactivate(self):
        self.active = False

    def reactivate(self):
        self.active = True

# ==================================== ATUALIZADO HOJE =============================