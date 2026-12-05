import requests

from parser import UniversalParser
from ui import ask
from config import TIMEOUT,FIELDS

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
                parser = UniversalParser()
                print(f" Контейнеров div.quote: {parser.count_matches(response.text,'div.quote')}")
                
                rows = parser.parse_page(response.text, response.url, FIELDS, "div.quote")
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