import requests
from urllib.parse import urljoin
from bs4 import BeautifulSoup

from ui import ask
from config import TIMEOUT,FIELDS
def extract(block, selector, attribute, base_url):
    """Достаёт одно значение из блока. Возвращает строку (возможно, пустую)."""
    element = block.select_one(selector)
    if element is None:
        return ""
    if attribute:
        value = element.get(attribute, "")
        if attribute in ("href",'src') and value:
            value = urljoin(base_url,value)
    else:
        value = element.get_text(" ", strip = True)

    return " ".join(value.split())

def parse_page(html, base_url, fields, container):
    """Разбирает HTML и возвращает список словарей."""
    soup = BeautifulSoup(html,'html.parser')
    rows = []
    for block in soup.select(container):
        row = {}
        for name, selector, attribute in fields:
            row[name] = extract(block,selector,attribute, base_url)
        rows.append(row)
    return rows

def main():
    # Указывать URL сайта https://quotes.toscrape.com/ для начала
    url = ask(" Укажите URL сайта. ")
    if not url:
        print(" URL не должен быть пустой.")
        return
    if url.startswith(('http://','https://')):
        try:
            response = requests.get(url, timeout=TIMEOUT)
            if response.status_code >= 400:
                print(" Сервер вернул ошибку HTTP", response.status_code)
            elif response.status_code == 200:
                print(" Сайт загружен. ")
                print(" Длина HTML:", len(response.text))
                soup = BeautifulSoup(response.text,'html.parser')
                print(f" Заголовок : {soup.title.string}" if soup.title else "")
                print(f" Контейнеров div.quote: {len(soup.select("div.quote"))}")
                
                rows = parse_page(response.text, response.url, FIELDS, "div.quote")
                print(f" Записей: {len(rows)}") # Вывод таблицы
                for number, row in enumerate(rows, start = 1):
                    print(" ", number, "|", row["Автор"], "|", row["Цитата"][:50])

            else:
                print(" Статус:", response.status_code)
                print(" Длина HTML:", len(response.text))
        except requests.exceptions.InvalidURL:
            print(" Некорректный URL")
        except requests.exceptions.Timeout:
            print(" Превышено время ожидания")
        except requests.exceptions.ConnectionError:
            print(" Не удалось подключиться к сайту")
        except requests.exceptions.RequestException as error:
            print(" Ошибка запроса:", error)
    else:
        print(" Некорректная ссылка: URL должен начинаться с http:// или https://")

if __name__ == "__main__":
    main()