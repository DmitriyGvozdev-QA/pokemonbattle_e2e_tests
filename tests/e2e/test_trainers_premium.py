from locators.premium_page_locators import PremiumPageLocators
from locators.trainers_page_locators import TrainersPageLocators


# 2. тест на переход со страницы тренера в раздел покупки Премиума

def test_trainers_premium(driver, authorized_user):
    driver.implicitly_wait(1)
    driver.find_element(*TrainersPageLocators.trainer_card_header).click()
    driver.find_element(*PremiumPageLocators.trainer_cart_premium).click()
    assert driver.current_url == "https://pokemonbattle.ru/premium"

