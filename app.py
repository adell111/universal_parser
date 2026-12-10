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
from config import USER_AGENT, TIMEOUT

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
    "Разобрать страницу и показать таблицу"
]
class App:
    def __init__(self, url = "", container = "div.quote", fields = None, html = "",  base_url = ""):
        self.url = url
        self.container = container
        self.fields = fields or list(DEFAULT_FIELDS)
        self.html = html
        self.base_url = base_url
        self.parser = UniversalParser()
        self.fetcher = PageFetcher(TIMEOUT, USER_AGENT)
        self.table = None

    def run(self):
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
            pause()

    def _load_page(self):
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
        if not self.html:
            print_message("Сначала загрузите страницу (пункт 1)")
            return None
        rows = self.parser.parse_page(self.html, self.base_url, self.fields, self.container)
        names = [f.name for f in self.fields]
        return ParsedTable(rows, names)

    def _set_container(self):
        print("Функция пока не реализована.\n")

    def _edit_fields(self):
        print("Функция пока не реализована.\n")

    def _preview(self):
        table = self._build_table()
        if table is None:
            return
        print_table(table, 5)
        if table.count > 5:
            print(f"Показано 5 из {table.count}")

    def _parse(self):
        table = self._build_table()
        if table is None:
            return
        self.table = table
        if self.table.is_empty:
            print_message("Ничего не найдено. Проверьте контейнер и селекторы.")
        print_table(self.table)


