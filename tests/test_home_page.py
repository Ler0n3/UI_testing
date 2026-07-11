import pytest
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


@pytest.mark.ui
def test_home_page_elements(browser, base_url):
    """Проверка наличия 5 элементов на главной странице PrestaShop."""
    browser.get(base_url)
    wait = WebDriverWait(browser, 10)

    # 1. Логотип
    logo = wait.until(EC.visibility_of_element_located((By.CSS_SELECTOR, 'img.logo')))
    assert logo.is_displayed(), 'Логотип не найден'

    # 2. Строка поиска
    search_input = wait.until(EC.visibility_of_element_located((By.NAME, 's')))
    assert search_input.is_displayed(), 'Поле поиска не найдено'

    # 3. Иконка корзины
    cart_icon = wait.until(EC.visibility_of_element_located((By.CSS_SELECTOR, 'i.material-icons.shopping-cart')))
    assert cart_icon.is_displayed(), 'Иконка корзины не найдена'

    # 4. Ссылка 'Sign in'
    sign_in_link = wait.until(EC.element_to_be_clickable((By.CSS_SELECTOR, 'a[title="Log in to your customer account"]')))
    assert sign_in_link.is_displayed(), 'Ссылка "Sign in" не найдена'

    # 5. Заголовок 'Popular Products'
    popular_title = wait.until(EC.visibility_of_element_located(
        (By.XPATH, '//h2[contains(text(), "Popular Products")]')
    ))
    assert popular_title.is_displayed(), 'Заголовок "Popular Products" не найден'