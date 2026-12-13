"""
Разбор HTML: извлечение полей, карточек и ссылок пагинации.
"""
from bs4 import BeautifulSoup
from urllib.parse import urljoin
import soupsieve
from soupsieve.util import SelectorSyntaxError

class UniversalParser:
    def _extract(self, block, field, base_url):
        """Достаёт одно значение из блока. Возвращает строку (возможно, пустую)."""
        element = block.select_one(field.selector)
        if element is None:
            return ""
        if field.attribute:
            value = element.get(field.attribute, "")
            if field.attribute in ("href","src") and value:
                value = urljoin(base_url,value)
        else:
            value = element.get_text(" ", strip=True)

        return " ".join(value.split())
    
    def parse_page(self, html, base_url, fields, container = ""):
        """Разбирает HTML и возвращает список словарей."""
        soup = BeautifulSoup(html, 'html.parser')
        blocks = soup.select(container) if container else [soup]
        rows = []
        for block in blocks:
            row = {}
            for field in fields:
                row[field.name] = self._extract(block, field, base_url)
            rows.append(row)
        return rows
    
    def preview(self, html, base_url, field, container=""):
        """Возвращает первое значение поля — для проверки селектора."""
        soup = BeautifulSoup(html,'html.parser')
        block = soup.select_one(container) if container else soup
        if block is None:
            return ""
        return self._extract(block, field, base_url)

    def count_matches(self, html, selector):
        """Считает количество найденных элементов"""
        soup = BeautifulSoup(html, "html.parser")
        elements = soup.select(selector)
        return len(elements)

    def validate_selector(self, selector):
        """Валидирует селектор."""
        if not selector.strip():
            return False, "Селектор не может быть пустой."
        try:
            soupsieve.compile(selector)
            return True, ""
        except SelectorSyntaxError as e:
            return False, "Селектор задан неправильно."

    def get_next_link(self, html, selector="li.next > a"):
        """Возвращает абсолютный/относительный href ссылки «дальше» или пустую строку."""
        soup = BeautifulSoup(html, "html.parser")
        link = soup.select_one(selector)
        if link is None:
            return ""
        href = link.get("href", "")
        return href
