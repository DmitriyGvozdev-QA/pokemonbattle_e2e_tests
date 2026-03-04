from locators.trainers_page import TrainersPageLocators
from locators.achievements_icon import AchievementsBeginningLocators

# 3. тест на проверку активности ачивки «Начало большого пути»

def test_achievements_icon_beginning(driver, authorized_user):
    driver.implicitly_wait(1)
    driver.find_element(*TrainersPageLocators.trainer_card_header).click()
    elem = driver.find_element(*AchievementsBeginningLocators.beginning_icon_active)
    assert elem.is_displayed(), f"Ачивка 'Начало большого пути' не отображается"

