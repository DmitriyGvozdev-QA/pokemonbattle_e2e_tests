from locators.trainers_page_locators import TrainersPageLocators
from locators.achievements_icon_locators import AchievementsBeginningLocators

# 3. тест на проверку активности ачивки «Начало большого пути»

def test_achievements_icon_beginning(driver, authorized_user):
    driver.implicitly_wait(1)
    driver.find_element(*TrainersPageLocators.trainer_card_header).click()
    driver.find_element(*AchievementsBeginningLocators.beginning_icon_active)
