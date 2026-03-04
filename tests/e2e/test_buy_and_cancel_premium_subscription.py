from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait

from data.test_trainer_data import CARD_NUMBER, CARD_NAME, CARD_CVV, SECURE_CODE
from locators.buy_a_premium_subscription import SubscriptionPremiumLocators
from locators.cancel_a_premium_subscription import CancelPremiumLocators
from locators.trainers_page import TrainersPageLocators


# 4. тест на покупку Премиума (начинаем со страницы https://pokemonbattle.ru/premium)

def test_buy_premium_from_premium_page(driver, authorized_user, сhecking_premium):
    driver.refresh()
    WebDriverWait(driver, 5).until(EC.element_to_be_clickable(TrainersPageLocators.trainer_card_header))
    driver.find_element(*TrainersPageLocators.trainer_card_header).click()

    WebDriverWait(driver, 5).until(EC.element_to_be_clickable(SubscriptionPremiumLocators.premium_button))
    driver.find_element(*SubscriptionPremiumLocators.premium_button).click()

    WebDriverWait(driver, 5).until(EC.url_to_be("https://pokemonbattle.ru/premium"))
    assert driver.current_url == "https://pokemonbattle.ru/premium", f"Ожидался URL /premium"

    WebDriverWait(driver, 5).until(EC.element_to_be_clickable(SubscriptionPremiumLocators.days_input))
    driver.find_element(*SubscriptionPremiumLocators.days_input).click()

    WebDriverWait(driver, 5).until(EC.element_to_be_clickable(SubscriptionPremiumLocators.days_input))
    driver.find_element(*SubscriptionPremiumLocators.days_input).send_keys("30")

    WebDriverWait(driver, 5).until(EC.element_to_be_clickable(SubscriptionPremiumLocators.payments_button))
    driver.find_element(*SubscriptionPremiumLocators.payments_button).click()

    WebDriverWait(driver, 5).until(EC.url_to_be("https://pokemonbattle.ru/payment/0"))
    assert driver.current_url == "https://pokemonbattle.ru/payment/0", f"Ожидался URL /payment/0"

    card_input = driver.find_element(*SubscriptionPremiumLocators.input_card_number)
    card_input.click()
    driver.execute_script("arguments[0].value = arguments[1];", card_input, CARD_NUMBER)

    WebDriverWait(driver, 5).until(EC.element_to_be_clickable(SubscriptionPremiumLocators.input_card_date))
    date_input = driver.find_element(*SubscriptionPremiumLocators.input_card_date)
    date_input.click()
    date_input.send_keys("10/26")

    WebDriverWait(driver, 5).until(EC.element_to_be_clickable(SubscriptionPremiumLocators.input_card_cvv))
    driver.find_element(*SubscriptionPremiumLocators.input_card_cvv).click()

    WebDriverWait(driver, 5).until(EC.element_to_be_clickable(SubscriptionPremiumLocators.input_card_cvv))
    driver.find_element(*SubscriptionPremiumLocators.input_card_cvv).send_keys(CARD_CVV)

    WebDriverWait(driver, 5).until(EC.element_to_be_clickable(SubscriptionPremiumLocators.input_card_name))
    driver.find_element(*SubscriptionPremiumLocators.input_card_name).click()

    WebDriverWait(driver, 5).until(EC.element_to_be_clickable(SubscriptionPremiumLocators.input_card_name))
    driver.find_element(*SubscriptionPremiumLocators.input_card_name).send_keys(CARD_NAME)

    WebDriverWait(driver, 5).until(EC.element_to_be_clickable(SubscriptionPremiumLocators.input_payment))
    driver.find_element(*SubscriptionPremiumLocators.input_payment).click()

    WebDriverWait(driver, 5).until(EC.url_to_be("https://pokemonbattle.ru/payment_3ds"))
    assert driver.current_url == "https://pokemonbattle.ru/payment_3ds", f"Ожидался URL /payment_3ds"

    WebDriverWait(driver, 5).until(EC.element_to_be_clickable(SubscriptionPremiumLocators.input_secure_code))
    secure_code = driver.find_element(*SubscriptionPremiumLocators.input_secure_code)
    secure_code.click()
    secure_code.send_keys(SECURE_CODE)

    WebDriverWait(driver, 5).until(EC.element_to_be_clickable(SubscriptionPremiumLocators.input_payment2))
    driver.find_element(*SubscriptionPremiumLocators.input_payment2).click()

    WebDriverWait(driver, 5).until(EC.url_to_be("https://pokemonbattle.ru/payment_success"))
    assert driver.current_url == "https://pokemonbattle.ru/payment_success", f"Ожидался URL /payment_success"

    WebDriverWait(driver, 5).until(EC.element_to_be_clickable(SubscriptionPremiumLocators.button_in_shop))
    driver.find_element(*SubscriptionPremiumLocators.button_in_shop).click()

    WebDriverWait(driver, 5).until(EC.url_to_be("https://pokemonbattle.ru/premium"))
    wait = WebDriverWait(driver, 10)
    elem = wait.until(EC.visibility_of_element_located(SubscriptionPremiumLocators.success_premium))


# 5. тест на отмену Премиума (начинаем со страницы https://pokemonbattle.ru/premium)

def test_buy_cancel_premium_from_premium_page(driver, authorized_user, сhecking_premium):
    driver.refresh()
    WebDriverWait(driver, 5).until(EC.element_to_be_clickable(TrainersPageLocators.trainer_card_header))
    driver.find_element(*TrainersPageLocators.trainer_card_header).click()

    WebDriverWait(driver, 5).until(EC.element_to_be_clickable(SubscriptionPremiumLocators.premium_button))
    driver.find_element(*SubscriptionPremiumLocators.premium_button).click()

    WebDriverWait(driver, 5).until(EC.url_to_be("https://pokemonbattle.ru/premium"))
    assert driver.current_url == "https://pokemonbattle.ru/premium", f"Ожидался URL /premium"

    WebDriverWait(driver, 5).until(EC.element_to_be_clickable(SubscriptionPremiumLocators.days_input))
    driver.find_element(*SubscriptionPremiumLocators.days_input).click()

    WebDriverWait(driver, 5).until(EC.element_to_be_clickable(SubscriptionPremiumLocators.days_input))
    driver.find_element(*SubscriptionPremiumLocators.days_input).send_keys("30")

    WebDriverWait(driver, 5).until(EC.element_to_be_clickable(SubscriptionPremiumLocators.payments_button))
    driver.find_element(*SubscriptionPremiumLocators.payments_button).click()

    WebDriverWait(driver, 5).until(EC.url_to_be("https://pokemonbattle.ru/payment/0"))
    assert driver.current_url == "https://pokemonbattle.ru/payment/0", f"Ожидался URL /payment/0"

    card_input = driver.find_element(*SubscriptionPremiumLocators.input_card_number)
    card_input.click()
    driver.execute_script("arguments[0].value = arguments[1];", card_input, CARD_NUMBER)

    WebDriverWait(driver, 5).until(EC.element_to_be_clickable(SubscriptionPremiumLocators.input_card_date))
    date_input = driver.find_element(*SubscriptionPremiumLocators.input_card_date)
    date_input.click()
    date_input.send_keys("10/26")

    WebDriverWait(driver, 5).until(EC.element_to_be_clickable(SubscriptionPremiumLocators.input_card_cvv))
    driver.find_element(*SubscriptionPremiumLocators.input_card_cvv).click()

    WebDriverWait(driver, 5).until(EC.element_to_be_clickable(SubscriptionPremiumLocators.input_card_cvv))
    driver.find_element(*SubscriptionPremiumLocators.input_card_cvv).send_keys(CARD_CVV)

    WebDriverWait(driver, 5).until(EC.element_to_be_clickable(SubscriptionPremiumLocators.input_card_name))
    driver.find_element(*SubscriptionPremiumLocators.input_card_name).click()

    WebDriverWait(driver, 5).until(EC.element_to_be_clickable(SubscriptionPremiumLocators.input_card_name))
    driver.find_element(*SubscriptionPremiumLocators.input_card_name).send_keys(CARD_NAME)

    WebDriverWait(driver, 5).until(EC.element_to_be_clickable(SubscriptionPremiumLocators.input_payment))
    driver.find_element(*SubscriptionPremiumLocators.input_payment).click()

    WebDriverWait(driver, 5).until(EC.url_to_be("https://pokemonbattle.ru/payment_3ds"))
    assert driver.current_url == "https://pokemonbattle.ru/payment_3ds", f"Ожидался URL /payment_3ds"

    WebDriverWait(driver, 5).until(EC.element_to_be_clickable(SubscriptionPremiumLocators.input_secure_code))
    secure_code = driver.find_element(*SubscriptionPremiumLocators.input_secure_code)
    secure_code.click()
    secure_code.send_keys(SECURE_CODE)

    WebDriverWait(driver, 5).until(EC.element_to_be_clickable(SubscriptionPremiumLocators.input_payment2))
    driver.find_element(*SubscriptionPremiumLocators.input_payment2).click()

    WebDriverWait(driver, 5).until(EC.url_to_be("https://pokemonbattle.ru/payment_success"))
    assert driver.current_url == "https://pokemonbattle.ru/payment_success", f"Ожидался URL /payment_success"

    WebDriverWait(driver, 5).until(EC.element_to_be_clickable(SubscriptionPremiumLocators.button_in_shop))
    driver.find_element(*SubscriptionPremiumLocators.button_in_shop).click()

    WebDriverWait(driver, 5).until(EC.url_to_be("https://pokemonbattle.ru/premium"))
    wait = WebDriverWait(driver, 10)
    elem = wait.until(EC.visibility_of_element_located(SubscriptionPremiumLocators.success_premium))


    WebDriverWait(driver, 5).until(EC.element_to_be_clickable(TrainersPageLocators.trainer_card_header))
    driver.find_element(*TrainersPageLocators.trainer_card_header).click()

    WebDriverWait(driver, 5).until(EC.element_to_be_clickable(SubscriptionPremiumLocators.premium_button))
    driver.find_element(*SubscriptionPremiumLocators.premium_button).click()

    WebDriverWait(driver, 5).until(EC.element_to_be_clickable(CancelPremiumLocators.cancel_button))
    driver.find_element(*CancelPremiumLocators.cancel_button).click()

    WebDriverWait(driver, 5).until(EC.element_to_be_clickable(CancelPremiumLocators.cancel_button2))
    driver.find_element(*CancelPremiumLocators.cancel_button2).click()

    # WebDriverWait(driver, 5).until(EC.element_to_be_clickable(CancelPremiumLocators.cancellation_message))
    # driver.find_element(*CancelPremiumLocators.cancellation_message)

    WebDriverWait(driver, 5).until(EC.url_to_be("https://pokemonbattle.ru/premium"))
    wait = WebDriverWait(driver, 10)
    elem2 = wait.until(EC.visibility_of_element_located(CancelPremiumLocators.cancellation_message))


