from parser import UniversalParser
from fetcher import PageFetcher
from ui import ask
from config import TIMEOUT,FIELDS, USER_AGENT

def main():
    # Указывать URL сайта https://quotes.toscrape.com/ для начала
    url = ask(" Укажите URL сайта (https://quotes.toscrape.com/):") or "https://quotes.toscrape.com/"
    parser = UniversalParser()
    fetcher = PageFetcher(TIMEOUT,USER_AGENT)
    if not url:
        print(" URL не должен быть пустой.")
        return
    ok, payload, final_url = fetcher.fetch(url)
    if not ok:
        print(payload)
        return
    print(" Сайт загружен. ")
    print(" Длина HTML:", len(payload))
    print(f" Контейнеров div.quote: {parser.count_matches(payload,'div.quote')}")
    rows = parser.parse_page(payload, final_url, FIELDS, "div.quote")
    print(f" Записей: {len(rows)}") # Вывод таблицы
    for number, row in enumerate(rows, start = 1):
        print(" ", number, "|", row["Автор"], "|", row["Цитата"][:50])

if __name__ == "__main__":
    main()