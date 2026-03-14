import allure
from requests import Session

class ApiSession:
    def __init__(self, session: Session):
        self.session = session


    def _send(self, method: str, url: str, **kwargs):
        response = self.session.request(method=method, url=url, **kwargs)
        allure.attach(
           body=f"Request:\n"
                f"URL: {url}\n"
                f"Method: {method}\n"
                f"Headers: {dict(response.request.headers)}\n"
                f"Body: {response.request.body}\n\n"
                f"Response:\n"
                f"Status Code: {response.status_code}\n"
                f"Headers: {dict(response.headers)}\n"
                f"Body: {(response.json())}",
            name="Детальная информация о запросе и ответе",
            attachment_type=allure.attachment_type.TEXT
        )
        return response

    @allure.step("GET-запрос к адресу {url}")
    def get(self, url: str, **kwargs):
        return self._send("GET", url=url, **kwargs)

    @allure.step("POST-запрос к адресу {url}")
    def post(self, url: str, **kwargs):
        return self._send("POST", url=url, **kwargs)

    @allure.step("PATCH-запрос к адресу {url}")
    def patch(self, url: str, **kwargs):
        return self._send("PATCH", url=url, **kwargs)
