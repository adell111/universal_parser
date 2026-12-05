import requests


class PageFetcher:
    def __init__(self, timeout, user_agent):
        self.user_agent = user_agent
        self.headers = {"User-Agent": user_agent}
        self.timeout = timeout
        self.session = requests.Session()
        self.session.headers.update(self.headers)
    def fetch(self, url):
        if not url.strip():
            return False, "Пустой URL", ""
        if url.strip().startswith(('http://','https://')):
            try:
                response = self.session.get(url,timeout=self.timeout)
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