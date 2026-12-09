'''
Пользовательский интерфейс. Проверка данных
То, как компьютер общается с пользователем.
'''
from models import ParsedTable

def ask(prompt):
    return input(prompt).strip()

def show_menu(title: str, items: list, exit_text = "Выход"):
    print("=== " + title.strip() + " ===")
    for index, item in enumerate(items, start = 1):
        print(f"{index}. {item.strip()}")
    print(f"0. {exit_text}")

def ask_choice(count) -> int:
    try:
        choice = int(input("Ваш выбор: "))
        if 0 <= choice <= count:
            return choice
        else:
            print("Такого варианта нет.\n")
            return
    except ValueError:
        print("Введите целое число!\n")
        return
    
def print_table(ParsedTable, max_lines):
    pass

def print_message(text):
    pass

def pause():
    input("Нажмите Enter чтобы продолжить...\n")