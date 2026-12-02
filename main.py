from ui import ask
from config import TIMEOUT
import requests

def main():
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