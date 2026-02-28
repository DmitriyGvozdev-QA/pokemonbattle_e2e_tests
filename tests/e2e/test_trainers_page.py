from locators.trainers_page_locators import TrainersPageLocators

# 1. тест на переход на страницу тренера с главной (в авторизованном состоянии)

def test_trainers_page(driver, authorized_user):
    driver.implicitly_wait(1)

    driver.find_element(*TrainersPageLocators.trainer_card_header).click()
