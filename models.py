"""
Модели данных: поле и таблица результатов.
"""
class Field:
    """Поле с названием, селектором и атрибутом.
    
    Принимает:
        Название поля
        Селектор
        Атрибут (по умолчанию пустой)
    """
    def __init__(self, name: str, selector: str, attribute: str =""):
        """Создаёт поле и убирает лишние пробелы."""
        self.name = (name or "").strip()
        self.selector = (selector or "").strip()
        self.attribute = (attribute or "").strip()

    def to_dict(self):
        """Превращает поле в словарь.

        Возвращает:
            словарь с ключами name, selector, attribute.
        """
        return {
            "name": self.name,
            "selector": self.selector,
            "attribute": self.attribute
        }
    @staticmethod
    def from_dict(data: dict):
        """Создаёт поле из словаря.

        Принимает:
            data - словарь с ключами name, selector, attribute.

        Возвращает:
            Field.
        """
        return Field(data.get("name",""), data.get("selector",""),data.get("attribute","") )

class ParsedTable:
    """Таблица результатов парсинга. Записи и имена колонок.

    Хранит список словарей (по одной записи на элемент) и список имён
    колонок, по которым выполняются поиск и сортировка.

    Принимает:
        rows: список записей, по умолчанию пустой.
        field_names: список имён колонок, по умолчанию пустой.
    """
    def __init__(self, rows = None, field_names = None):
        """Сохраняет записи и имена колонок."""
        self._rows = rows or []
        self._field_names = field_names or []

    @property
    def rows(self):
        """Возвращает список записей."""
        return self._rows

    @property
    def field_names(self):
        """Возвращает имена колонок."""
        return self._field_names
    
    @property
    def count(self):
        """Возвращает количество записей."""
        return len(self._rows)

    @property
    def is_empty(self):
        """Проверяет, что записей нет."""
        return self.count == 0       
        
    def find(self,text):
        """Ищет записи, содержащие подстроку, во всех колонках.

        Принимает:
            text: строка поиска; числа приводятся к строке.

        Возвращает:
            list[dict]: подходящие записи в исходном порядке.
            Пустой список, если запрос пустой или ничего не найдено.
        """
        result = []
        text = str(text)
        search = text.lower().strip()
        if not search:
            return []
        for row in self._rows:
            for name in self._field_names:
                value = str(row.get(name,"")).lower()
                if search in value:
                    result.append(row)
                    break
        return result

    @staticmethod
    def _sort_key(value: str):
        """Строит ключ для сортировки одного значения ячейки
        """
        try:
            num = float(str(value).replace(',','.'))
            return (0, num)
        except ValueError:
            return (1, str(value).lower())

    def sorted_by(self, column: str, reverse = False) -> ParsedTable:
        """Возвращает новую таблицу, отсортированную по колонке.
        Принимает:
            column: имя колонки из поля field_names.
            reverse: True — сортировка в обратном порядке.

        Возвращает:
            ParsedTable: новая таблица. Если колонки нет, возвращается
            копия с исходным порядком записей.
        """
        if column not in self._field_names:
            return ParsedTable(self._rows,self._field_names)
        result: list[dict] = []
        empty: list[dict] = []
        for row in self._rows:
            value = row.get(column,"")
            if value:
                result.append(row)
            else:
                empty.append(row)
        sort_rows = sorted(result, key=lambda row: ParsedTable._sort_key(row.get(column, "")), reverse = reverse)
        return ParsedTable(sort_rows + empty, self._field_names)
