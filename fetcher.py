"""
Загрузка страниц и обработка сетевых ошибок.
"""
import requests


class PageFetcher:
    """Загружает HTML-страницы и приводит сетевые ошибки к единому виду.
    
    Создаёт requests.Session. Любая проблема возвращается как сообщение об ошибке

    Принимает:
        timeout: максимальное время ожидаания ответа
        user_agent: настройки того, как клиент представляется для сервера.
    """
    def __init__(self, timeout, user_agent):
        """Сохраняет настройки и создаёт сессию с User-Agent."""
        self.user_agent = user_agent
        self.headers = {"User-Agent": user_agent}
        self.timeout = timeout
        self.session = requests.Session()
        self.session.headers.update(self.headers)

    def fetch(self, url):
        """Загружает страницу по URL

        Принимает:
            url: адрес страницы

        Возвращает:
            Кортеж из трёх элементов:
            (False, сообщение об ошибке, "") - при любой ошибке
            (True, html страницы, final_ulr) - при успехе, где final_url - URL страницы по перенаправлений.
        """
        if not url.strip():
            return False, "Пустой URL", ""
        if url.strip().startswith(('http://','https://')):
            try:
                response = self.session.get(url.strip(),timeout=self.timeout)
                status = response.status_code
                if status >= 400:
                    return False, f"Сервер вернул ошибку: {status}", ""
                elif 200 <= status < 300:
                    if response.text:
                        return True, response.text, response.url
                    else:
                        return False, "Сервер вернул пустую страницу.", ""
                else:
                    return False, f"Сервер вернул перенаправление HTTP {status}", ""
            except requests.exceptions.InvalidURL:
                return False, "Некорректный URL", ""
            except requests.exceptions.Timeout:
                return False, "Превышено время ожидания", ""
            except requests.exceptions.ConnectionError:
                return False, "Не удалось подключиться к сайту", ""
            except requests.exceptions.RequestException as error:
                return False, f"Ошибка запроса: {error}", ""
        else:
            return False, "Некорректная ссылка: URL должен начинаться с http:// или https://", ""    