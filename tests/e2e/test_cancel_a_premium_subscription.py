from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

from data.test_trainer_data import CARD_NUMBER, CARD_NAME, CARD_CVV, SECURE_CODE
from locators.buy_a_premium_subscription_locators import SubscriptionPremiumLocators
from locators.cancel_a_premium_subscription import CancelPremiumLocators
from locators.trainers_page_locators import TrainersPageLocators
from selenium.webdriver.support.ui import WebDriverWait


# 4. тест на покупку Премиума (начинаем со страницы https://pokemonbattle.ru/premium)

def test_buy_premium_from_premium_page(driver, authorized_user, сhecking_premium):
    driver.refresh()
    driver.implicitly_wait(2)
    driver.find_element(*TrainersPageLocators.trainer_card_header).click()
    driver.find_element(*SubscriptionPremiumLocators.premium_button).click()

    WebDriverWait(driver, 5).until(EC.url_to_be("https://pokemonbattle.ru/premium"))
    assert driver.current_url == "https://pokemonbattle.ru/premium"

    driver.find_element(*SubscriptionPremiumLocators.days_input).click()
    driver.find_element(*SubscriptionPremiumLocators.days_input).send_keys("30")
    driver.find_element(*SubscriptionPremiumLocators.payments_button).click()

    WebDriverWait(driver, 5).until(EC.url_to_be("https://pokemonbattle.ru/payment/0"))
    assert driver.current_url == "https://pokemonbattle.ru/payment/0"

    card_input = driver.find_element(*SubscriptionPremiumLocators.input_card_number)
    card_input.click()
    driver.execute_script("arguments[0].value = arguments[1];", card_input, CARD_NUMBER)
    date_input = driver.find_element(*SubscriptionPremiumLocators.input_card_date)
    date_input.click()
    date_input.send_keys("1")
    date_input.send_keys("0")
    date_input.send_keys("/")
    date_input.send_keys("2")
    date_input.send_keys("6")
    driver.find_element(*SubscriptionPremiumLocators.input_card_cvv).click()
    driver.find_element(*SubscriptionPremiumLocators.input_card_cvv).send_keys(CARD_CVV)
    driver.find_element(*SubscriptionPremiumLocators.input_card_name).click()
    driver.find_element(*SubscriptionPremiumLocators.input_card_name).send_keys(CARD_NAME)
    driver.find_element(*SubscriptionPremiumLocators.input_payment).click()

    WebDriverWait(driver, 5).until(EC.url_to_be("https://pokemonbattle.ru/payment_3ds"))
    assert driver.current_url == "https://pokemonbattle.ru/payment_3ds"
    secure_code = driver.find_element(*SubscriptionPremiumLocators.input_secure_code)
    secure_code.click()
    secure_code.send_keys(SECURE_CODE)

    wait = WebDriverWait(driver, 2)
    input_payment2 = wait.until(EC.element_to_be_clickable(SubscriptionPremiumLocators.input_payment))
    input_payment2.click()

    WebDriverWait(driver, 5).until(EC.url_to_be("https://pokemonbattle.ru/payment_success"))
    assert driver.current_url == "https://pokemonbattle.ru/payment_success"

    WebDriverWait(driver, 5).until(EC.element_to_be_clickable(SubscriptionPremiumLocators.button_in_shop))
    driver.find_element(*SubscriptionPremiumLocators.button_in_shop).click()

    WebDriverWait(driver, 5).until(EC.url_to_be("https://pokemonbattle.ru/premium"))
    driver.find_element(*SubscriptionPremiumLocators.success_premium)

    driver.find_element(*TrainersPageLocators.trainer_card_header).click()
    driver.find_element(*SubscriptionPremiumLocators.premium_button).click()
    button_cancel = driver.find_element(*CancelPremiumLocators.cancel_button)
    button_cancel.click()
    WebDriverWait(driver, 5).until(EC.element_to_be_clickable(CancelPremiumLocators.cancel_button2))
    driver.find_element(*CancelPremiumLocators.cancel_button2).click()

    driver.find_element(*CancelPremiumLocators.cancellation_message)
