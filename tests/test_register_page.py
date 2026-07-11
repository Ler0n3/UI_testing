import pytest
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


@pytest.mark.ui
def test_register_page_elements(browser, base_url):
    """Проверка наличия элементов на странице регистрации PrestaShop."""
    # Исправленный URL для регистрации
    register_url = base_url.rstrip('/') + '/registration'
    browser.get(register_url)
    wait = WebDriverWait(browser, 10)

    # 1. Заголовок страницы 'Create an account'
    header = wait.until(EC.visibility_of_element_located((By.TAG_NAME, 'h1')))
    assert header.is_displayed(), 'Заголовок страницы не отображается'
    assert 'Create an account' in header.text, 'Заголовок не соответствует ожидаемому'

    # 2. Поле First Name
    firstname_input = wait.until(EC.visibility_of_element_located((By.ID, 'field-firstname')))
    assert firstname_input.is_displayed(), 'Поле First Name не найдено'

    # 3. Поле Email
    email_input = wait.until(EC.visibility_of_element_located((By.ID, 'field-email')))
    assert email_input.is_displayed(), 'Поле Email не найдено'

    # 4. Поле Password
    password_input = wait.until(EC.visibility_of_element_located((By.ID, 'field-password')))
    assert password_input.is_displayed(), 'Поле Password не найдено'

    # 5. Кнопка 'Save'
    save_btn = wait.until(EC.element_to_be_clickable((By.CSS_SELECTOR, 'button[type="submit"]')))
    assert save_btn.is_displayed(), 'Кнопка регистрации не найдена'