from locators.pokemons_list_locators import PokemonsListLocators


def test_login_page_header(driver):
    driver.get("https://pokemonbattle.ru/")
    assert driver.title == "Битва покемонов"


def test_main_page_redirect_to_login(driver):
    driver.get("https://pokemonbattle.ru/")
    assert driver.current_url == "https://pokemonbattle.ru/login"

def test_authorization_user(driver, authorized_user):
    driver.implicitly_wait(1)  #чтобы драйвер выполнял все find_elements в течении 1 сек


    driver.find_element(*PokemonsListLocators.trainer_card_id)
    assert driver.current_url == "https://pokemonbattle.ru/"




