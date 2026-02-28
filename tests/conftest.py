import os
from http import HTTPStatus

import pytest
import requests
from dotenv import load_dotenv
from selenium.webdriver import Chrome

from config.api_config import BASE_URL_LAVKA, AUTH_HEADERS
from config.api_helpers import ApiSession
from locators.login_page_locators import LoginPageLocators


@pytest.fixture
def driver():
    driver = Chrome()
    yield driver
    driver.quit()

@pytest.fixture(scope="session", autouse=True)
def load_envs():
    load_dotenv()

@pytest.fixture
def authorized_user(driver):
    driver.get("https://pokemonbattle.ru/")

    login_input = driver.find_element(*LoginPageLocators.login_input)
    login_input.send_keys(os.getenv("LOGIN"))
    password_input = driver.find_element(*LoginPageLocators.password_input)
    password_input.send_keys(os.getenv("PASSWORD"))

    login_button = driver.find_element(*LoginPageLocators.login_button)
    login_button.click()

    yield driver


# E2E-тест cценарий «Покупка Premium»

@pytest.fixture(scope="session")
def api_session():
    with requests.Session() as pokemon_session:
        pokemon_session.headers.update(AUTH_HEADERS)
        yield ApiSession(pokemon_session)


@pytest.fixture()
def сhecking_premium(api_session: ApiSession):
        response = api_session.get(
            BASE_URL_LAVKA + "/payments",
            headers=AUTH_HEADERS
        )
        if response.status_code != HTTPStatus.OK:
            pytest.fail(f"Не удалось получить историю платежей: {response.status_code}")
        body = response.json()
        has_premium = False
        for item in body.get("data", []):
            if item.get("order_type") == "premium" and item.get("status") == 1:
                has_premium = True
                break
        # Если есть - отменяем
        if has_premium:
            response = api_session.post(
                BASE_URL_LAVKA + "/cancel_premium",
                headers=AUTH_HEADERS
            )
            if response.status_code != HTTPStatus.OK:
                pytest.fail(f"Не удалось отменить премиум: {response.status_code}")

        yield
        api_session.post(
            BASE_URL_LAVKA + "/cancel_premium",
            headers=AUTH_HEADERS
        )

