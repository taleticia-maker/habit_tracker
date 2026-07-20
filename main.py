from habit import Habit
from habit_manager import HabitManager
from storage import Storage

storage = Storage()
manager = HabitManager()
manager.habits = storage.load()

while True:
    print("\n===== HABIT TRACKER =====\n")
    print("1 - Adicionar hábito")
    print("2 - Listar hábitos")
    print("3 - Marcar progresso")
    print("4 - Atualizar hábito")
    print("5 - Desativar hábito")
    print("6 - Reativar hábito")
    print("7 - Excluir hábito")
    print("0 - Sair\n")

    option = input("Escolha uma opção: ")
    if option == "1":

        name = input("\nNome: ").strip()
        if not name:
            print("O nome não pode ficar vazio.")
            continue

        description = input("Descrição: ").strip()
        if not description:
            print("A descrição não pode ficar vazia.")
            continue

        habit = Habit(name, description)
        if manager.add_habit(habit):
            storage.save(manager.habits)
            print("Hábito criado.\n")
        else:
            print("Já existe um hábito com esse nome.\n")

    elif option == "2":

        active, inactive = manager.list_habits()
        print("\n--- Hábitos Ativos ---")
        if active:
            for habit in active:
                print(habit)
                print()
        else:
            print("\nNenhum hábito ativo.\n")
        print("\n--- Hábitos Inativos ---")
        if inactive:
            for habit in inactive:
                print(habit)
                print()
        else:
            print("\nNenhum hábito inativo.\n")

    elif option == "3":

        active, inactive = manager.list_habits()
        if not active:
            print("\nNão há hábitos ativos.\n")
            continue
        print("\nHábitos ativos:")
        for i, habit in enumerate(active, start=1):
            print(f"{i} - {habit.name}")

        try:
            choice = int(input("\nEscolha um hábito: "))
            if choice < 1 or choice > len(active):
                print("\nOpção inválida.\n")
                continue
        except ValueError:
            print("\nDigite um número válido.\n")
            continue

        selected = active[choice - 1]
        manager.complete_habit(selected)
        storage.save(manager.habits)
        print("\nProgresso atualizado!\n")

    elif option == "4":

        name = input("Qual hábito deseja atualizar? ")
        new_name = input("Novo nome: ")
        description = input("Nova descrição: ")
        updated = manager.update_habit(
            name,
            new_name,
            description
        )
        if updated:
            storage.save(manager.habits)
            print("Hábito atualizado.")
        else:
            print("Hábito não encontrado.")

    elif option == "5":

        name = input("Nome do hábito: ")
        if manager.deactivate_habit(name):
            storage.save(manager.habits)
            print("Hábito desativado.")
        else:
            print("Hábito não encontrado.")

    elif option == "6":

        name = input("Nome do hábito: ")
        if manager.reactivate_habit(name):
            storage.save(manager.habits)
            print("Hábito reativado.")
        else:
            print("Hábito não encontrado.")

    elif option == "7":

        name = input("Nome do hábito: ")
        if manager.delete_habit(name):
            storage.save(manager.habits)
            print("Hábito excluído.")
        else:
            print("Hábito não encontrado.")

    elif option == "0":

        print("\nAté logo!\n")
        break

    else:

        print("\nOpção inválida.")