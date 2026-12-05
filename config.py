from models import Field

TIMEOUT = 15
FIELDS = [
    Field("Цитата", "span.text", ""),
    Field("Автор", "small.author", ""),
    Field("Тег", "div.tags > a.tag", ""),
    Field("Ссылка", "a", "href")
] # Имя, селектор, атрибут.

