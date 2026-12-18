"""
Приложение: меню и связка модулей.
"""
from urllib.parse import urljoin
from pathlib import Path

from models import Field,ParsedTable
from parser import UniversalParser
from fetcher import PageFetcher
from ui import (
    ask,
    show_menu,
    ask_choice,
    pause,
    print_table,
    print_message
)
from storage import save_csv, save_json
from config import USER_AGENT, TIMEOUT, DEFAULT_MAX_PAGES, DATA_DIR

DEFAULT_FIELDS = [
    Field("Цитата", "span.text", ""),
    Field("Автор", "small.author", ""),
    Field("Тег", "div.tags > a.tag", ""),
    Field("Ссылка", "a", "href")
] # Имя, селектор, атрибут.

MAIN_MENU = [
    "Задать URL и загрузить страницу",
    "Задать контейнер (селектор карточки)",
    "Настроить поля",
    "Предпросмотр (первые 5 записей)",
    "Разобрать страницу и показать таблицу",
    "Разобрать все страницы (пагинация)",
    "Сохранить результат",
    "Поиск по таблице",
    "Сортировка по колонке"
]

FIELD_MENU = [
    "Показать текущие поля",
    "Добавить поле",
    "Удалить поле",
    "Удалить все поля"
    ]

SAVE_MENU = [
    "Сохранить в CSV",
    "Сохранить в JSON"
]

class App:
    """Главный класс программы. Хранит настройки и связывает модули.

    Принимает:
        url - адрес страницы
        container - селектор карточки
        fields - список полей
        html - загруженный HTML
        base_url - адрес после загрузки
        next_selector - селектор ссылки на следующую страницу
    """
    def __init__(self, url = "", container = "div.quote", fields = None, html = "",  base_url = "", next_selector = "li.next > a"):
        """Создаёт парсер, загрузчик и пустую таблицу."""
        self.url = url
        self.container = container
        self.fields = fields or list(DEFAULT_FIELDS)
        self.html = html
        self.base_url = base_url
        self.parser = UniversalParser()
        self.fetcher = PageFetcher(TIMEOUT, USER_AGENT)
        self.table = None
        self.next_selector = next_selector

    def run(self):
        """Запускает главное меню и обрабатывает выбор пользователя."""
        while True:
            show_menu("Главное меню", MAIN_MENU)
            choice = ask_choice(len(MAIN_MENU))
            if choice == 0:
                break
            elif choice is None:
                continue
            elif choice == 1:
                self._load_page()
            elif choice == 2:
                self._set_container()
            elif choice == 3:
                self._edit_fields()
            elif choice == 4:
                self._preview()
            elif choice == 5:
                self._parse()
            elif choice == 6:
                self._pagination()
            elif choice == 7:
                self._save()
            elif choice == 8:
                self._search()
            elif choice == 9:
                self._sort()
            pause()

    def _load_page(self):
        """Спрашивает URL, загружает страницу и сохраняет HTML."""
        url = ask(" Укажите URL сайта (https://quotes.toscrape.com/):") or "https://quotes.toscrape.com/"
        ok, payload, final_url = self.fetcher.fetch(url)
        if not ok:
            print_message(payload)
            return
        self.url = url
        self.html = payload
        self.base_url = final_url
        print(" Сайт загружен. ")
        print(" Длина HTML:", len(payload)) 
        print(f" Контейнеров {self.container}: {self.parser.count_matches(payload, self.container)}")        
        if final_url != url:
            print(f"Перенаправление на {final_url}")

    def _build_table(self):
        """Строит таблицу из загруженной страницы.

        Возвращает:
            ParsedTable или None, если страница не загружена.
        """
        if not self.html:
            print_message("Сначала загрузите страницу (пункт 1)")
            return None
        rows = self.parser.parse_page(self.html, self.base_url, self.fields, self.container)
        names = [f.name for f in self.fields]
        return ParsedTable(rows, names)

    def _set_container(self):
        """Спрашивает селектор контейнера и сохраняет его."""
        sel = ask(f"Введите селектор контейнера [текущий: {self.container}] (Enter - оставить): ")
        if not sel:
            return
        ok, msg = self.parser.validate_selector(sel)
        if not ok:
            print_message(msg)
            return
        self.container = sel
        print("Контейнер сохранен.")
        if self.html:
            count_sel = self.parser.count_matches(self.html, sel)
            print(f"Карточек найдено: {count_sel}")
            if count_sel == 0:
                print("Возможно неверный селектор.")
        
    def _edit_fields(self):
        """Показывает меню настройки полей."""
        while True:
            show_menu("Настройка полей", FIELD_MENU, exit_text="Назад")
            choice = ask_choice(len(FIELD_MENU))
            if choice == 0:
                return
            elif choice is None:
                continue
            elif choice == 1:
                self._show_fields()
            elif choice == 2:
                self._add_field()
            elif choice == 3:
                self._remove_field()
            elif choice == 4:
                self._clean_table()
            pause()

    def _show_fields(self):
        """Выводит список текущих полей."""
        if not self.fields:
            print_message("Таблица пуста")
            return
        print(" | ".join(["Номер", "Название", "Селектор", "Атрибут"]))
        for num, field in enumerate(self.fields, start=1):
            name, selector, attribute = field.name, field.selector, field.attribute
            print(f"{num:<6}| {name:<8} | {selector:<9} | {attribute:<9}")

    def _add_field(self):
        """Спрашивает параметры и добавляет новое поле."""
        field_name = ask("Введите название имя поля: ")
        if not field_name:
            print_message("Название не может быть пустым.")
            return
    
        for field in self.fields:
            if field.name == field_name:
                print_message("Такое поле уже есть.") 
                return
            
        field_selector = ask("Введите селектор: ")
        ok, msg = self.parser.validate_selector(field_selector)
        if not ok:
            print_message(msg)
            return
        
        field_attribute = ask("Введите атрибут: ")
        self.fields.append(Field(field_name,field_selector,field_attribute))
        print("Поле добавлено.")
        if self.html:
            example = self.parser.preview(self.html, self.base_url, self.fields[-1], self.container)
            if not example:
                print_message("Селектор ничего не нашёл.")
            else:
                print(f"Пример значения: {example}")
            
    def _remove_field(self):
        """Удаляет выбранное поле."""
        if len(self.fields) == 1:
            print_message("Нельзя удалить последнее поле.")
            return
        self._show_fields()
        print("0. Выход.\n")
        print("Выберите поле, которое хотите удалить.")
        while True:
            choice = ask_choice(len(self.fields))
            if choice == 0:
                return
            elif choice is None:
                continue
            self.fields.pop(choice - 1)
            print("Поле удалено.")
            return
    def _clean_table(self):
        answer = ask('Введите "clean", чтобы удалить все поля: ')
        if answer.lower().strip() == "clean":
            self.fields = []
            print("Таблица успешно очищена.")
        else:
            print_message("Неверный ввод. Отмена удаления...")
            return
        
    def _preview(self):
        """Показывает первые 5 записей таблицы."""
        table = self._build_table()
        if table is None:
            return
        print_table(table, 5)
        if table.count > 5:
            print(f"Показано 5 из {table.count}")

    def _parse(self):
        """Разбирает страницу и сохраняет таблицу в self.table."""
        table = self._build_table()
        if table is None:
            return
        self.table = table
        if self.table.is_empty:
            print_message("Ничего не найдено. Проверьте контейнер и селекторы.")
        print_table(self.table)

    def _pagination(self):
        """Загружает несколько страниц подряд и собирает общую таблицу."""
        if not self.html: 
            print_message("Сначала загрузите страницу (пункт 1)")
            return
        sel = ask(f"Селектор ссылки «дальше» [текущий: {self.next_selector}] (Enter — оставить): ")
        if sel:
            ok, msg = self.parser.validate_selector(sel)
            if not ok:
                print_message(msg)
                return
            self.next_selector = sel

        answer = ask(f"Сколько страниц обработать? (Enter — {DEFAULT_MAX_PAGES}): ")
        if not answer:
            limit = DEFAULT_MAX_PAGES
        else:
            try:
                limit = int(answer)
            except ValueError:
                print_message("Нужно целое число.")
                return
        if limit < 1:
            print_message("Можно обработать минимум 1 страницу.")
            return
        url = self.base_url
        visited = set() 
        all_rows = []           
        pages = 0

        while pages < limit:
            if url in visited:
                break
            visited.add(url)
            ok, html, final_url = self.fetcher.fetch(url)
            if not ok:
                print_message(f"Страница {pages + 1}: {html}")
                break
            rows = self.parser.parse_page(html, final_url, self.fields, self.container)
            all_rows.extend(rows)
            pages += 1
            print(f"Страница {pages}: {final_url} — строк: {len(rows)}")
            next_href = self.parser.get_next_link(html, self.next_selector)
            if not next_href:
                if self.parser.count_matches(html, self.next_selector) > 0:
                    print_message("Ссылка «дальше» найдена, но у неё нет href. Проверьте селектор (нужен тег <a>).")
                break   
            url = urljoin(final_url, next_href)

        names = [f.name for f in self.fields]
        self.table = ParsedTable(all_rows, names)
        if self.table.is_empty:
            print_message("Ничего не найдено. Проверьте контейнер и селекторы.")
        print_table(self.table)
        print(f"Обработано страниц: {pages}, записей: {self.table.count}")

    def _save(self):
        """Сохраняет текущую таблицу в CSV или JSON."""
        if self.table is None:
            print_message("Сначала разберите страницу (пункт 5 или 6)")
            return
        if self.table.is_empty:
            print_message("Сохранять нечего: таблица пуста")
            return
        while True:
            show_menu("Формат файла", SAVE_MENU, exit_text="Назад")
            choice = ask_choice(len(SAVE_MENU))
            if choice == 0:
                break
            elif choice is None:
                continue
            elif choice == 1:
                file_name = ask("Имя файла [result.csv]: ") or "result.csv"
                if not file_name.lower().endswith(".csv"):
                    file_name += ".csv"
                path = Path(DATA_DIR) / file_name
                ok, msg = save_csv(str(path), self.table.field_names, self.table.rows)
                if not ok:
                    print_message(msg)
                    return
                print(msg)
                break

            elif choice == 2:
                file_name = ask("Имя файла [result.json]: ") or "result.json"
                if not file_name.lower().endswith(".json"):
                    file_name += ".json"
                path = Path(DATA_DIR) / file_name
                ok, msg = save_json(str(path), self.table.field_names, self.table.rows)
                if not ok:
                    print_message(msg)
                    return
                print(msg)
                break

    def _search(self):
        """Ищет текст по всем колонкам и оставляет найденные записи."""
        if self.table is None:
            print_message("Сначала разберите страницу (пункт 5 или 6)")
            return
        if self.table.is_empty:
            print_message("Таблица пуста.")
            return
        query = ask("Что искать: ")
        if not query:
            print_message("Пустой запрос.")
            return
        found = self.table.find(query)
        if not found:
            print_message(f"Ничего не найдено по запросу: {query}")
            return
        self.table = ParsedTable(found, self.table.field_names)
        print_table(self.table)
        print(f"Найдено: {self.table.count}")

    def _sort(self):
        """Сортирует таблицу по выбранной колонке."""
        if self.table is None:
            print_message("Сначала разберите страницу (пункт 5 или 6)")
            return
        if self.table.is_empty:
            print_message("Таблица пуста.")
            return
        
        names = self.table.field_names
        print("Выберите по какому полю сортировать.")
        show_menu("Колонки", names, exit_text="Назад")
        choice = ask_choice(len(names))
        if choice == 0 or choice is None:
            return 
        answer = ask("1 — по возрастанию, 2 — по убыванию [1]: ") or "1"
        reverse = answer == "2"
        self.table = self.table.sorted_by(names[choice - 1], reverse=reverse)
        print_table(self.table)
