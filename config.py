from models import Field

TIMEOUT = 15
USER_AGENT = (
    "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
    "AppleWebKit/537.36 (KHTML, like Gecko) "
    "Chrome/131.0.0.0 Safari/537.36"
)
FIELDS = [
    Field("Цитата", "span.text", ""),
    Field("Автор", "small.author", ""),
    Field("Тег", "div.tags > a.tag", ""),
    Field("Ссылка", "a", "href")
] # Имя, селектор, атрибут.

