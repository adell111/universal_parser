TIMEOUT = 15

FIELDS = [
    ("Цитата", "span.text", ""),
    ("Автор", "small.author", ""),
    ("Тег", "div.tags > a.tag", ""),
    ("Ссылка", "a", "href")
] # Имя, селектор, атрибут.

