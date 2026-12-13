'''
Пользовательский интерфейс. Проверка данных
То, как компьютер общается с пользователем.
'''
from models import ParsedTable

def ask(prompt):
    """Заправшивает ввод данных у пользователя через терминал"""
    return input(prompt).strip()

def show_menu(title: str, items: list, exit_text = "Выход"):
    """Выводит меню с заголовком и пунктами.
    
    Принимает:
        title - Заголовок меню
        items - пункты меню
        exit_text - по-умолчанию "Выход". Пункт выхода из меню
    """
    print("\n=== " + title.strip() + " ===")
    for index, item in enumerate(items, start = 1):
        print(f"{index}. {item.strip()}")
    print(f"0. {exit_text}")

def ask_choice(count: int | None) -> int:
    """Спрашивает у пользователя его выбор из списка.

    Принимает: 
        сount - количество вариантов ответа    
    """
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

def short(value: str):
    """Сокращает текст для 40 символов."""
    if len(value) > 40:
        return value[:40] + "..."
    return value

def print_table(table: ParsedTable, limit = None):
    """Выводит отформатированную таблицу данных
    
    Принимает:
        table - объект ParsedTable
        limit - макс. количество строк
    """
    if table.is_empty:
        print("Нет данных...")
        return
    names = table.field_names
    head = " | ".join(names)
    print(head)
    print("-" * len(head))
    rows = table.rows if limit is None else table.rows[:limit]
    for number, row in enumerate(rows, start = 1):
        line = []
        for name in names:
            line.append(short(str(row.get(name, "")).replace("\n"," ")))
        print(number, "|", " | ".join(line))


def print_message(text):
    """Выводит сообщение об ошибке"""
    print(f"[!] {text.strip()}")

def pause():
    """Задержка после выполнения функции"""
    input("Нажмите Enter чтобы продолжить...\n")