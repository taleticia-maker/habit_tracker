from datetime import date

class Habit:
    def __init__(self, name, description, creation_date=None, active=True, history=None):
        self.name = name
        self.description = description

        if creation_date is None:
            self.creation_date = date.today().isoformat()
        else:
            self.creation_date = creation_date

        self.active = True

        if history is None:
            self.history = []
        else:
            self.history = history

    @classmethod
    def from_dict(cls, data):

        return cls(
            name=data["name"],
            description=data["description"],
            creation_date=data["creation_date"],
            active=data["active"],
            history=data["history"]
        )

    def deactivate(self):
        self.active = False

    def reactivate(self):
        self.active = True

    def __str__(self):

        status = "Ativo" if self.active else "Inativo"

        return (
            f"\nNome: {self.name}\n"
            f"Descrição: {self.description}\n"
            f"Status: {status}\n"
        )

    def __repr__(self):
        return self.__str__()

    def to_dict(self):

        return {
            "name": self.name,
            "description": self.description,
            "creation_date": self.creation_date,
            "active": self.active,
            "history": self.history
        }