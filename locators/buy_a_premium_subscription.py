from selenium.webdriver.common.by import By

class SubscriptionPremiumLocators():
    premium_button = (By.XPATH, f"//div[@data-qa='premium']")
    days_input = (By.XPATH, f"//input[@class='auth__input profile__input k_input_days']")
    payments_button = (By.XPATH, f"//button[@id='buy-premium']")
    input_card_number = (By.XPATH, f"//input[@placeholder='0000 0000 0000 0000']")
    input_card_date = (By.XPATH, f"//div[@class='payment_form_card_form_input']/input[@placeholder='00/00']")
    input_card_cvv = (By.XPATH, f"//input[@placeholder='000']")
    input_card_name = (By.XPATH, f"//input[@class='style_1_base_input card_name']")
    input_payment = (By.XPATH, f"//button[@class='style_1_base_button_payment' and text()='Оплатить']")
    input_secure_code = (By.XPATH, f"//input[@placeholder='00000']")
    input_payment2 = (By.XPATH, f"//button[@class='style_1_base_button_payment' and text()='Оплатить']")
    button_in_shop = (By.XPATH, f"//button[@class='payment_status_back']")
    success_premium = (By.XPATH, f"//div[@class='k_title_premium' and text()='Премиум успешно подключен!']")


