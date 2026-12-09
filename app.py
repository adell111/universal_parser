from models import Field
from parser import UniversalParser
from fetcher import PageFetcher
from ui import (
    show_menu,
    ask_choice,
    pause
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
        print("Функция пока не реализована.\n")

    def _set_container(self):
        print("Функция пока не реализована.\n")

    def _edit_fields(self):
        print("Функция пока не реализована.\n")

    def _preview(self):
        print("Функция пока не реализована.\n")

    def _parse(self):
        print("Функция пока не реализована.\n")
