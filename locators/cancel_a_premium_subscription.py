from selenium.webdriver.common.by import By

class CancelPremiumLocators():
    cancel_button = (By.XPATH, f"//button[@id='cancel-premium']")
    cancel_button2 = (By.XPATH, f"//button[@id='cancel-go-premium']")
    cancellation_message = (By.XPATH, f"//div[@class='k_pre_title_premium k_big_font_premium' and text()='Вы отменили подписку :(']")
