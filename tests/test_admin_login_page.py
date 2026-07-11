import pytest
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


@pytest.mark.ui
def test_admin_login_page_elements(browser, base_url):
    """Проверка наличия элементов на странице логина администратора PrestaShop."""
    admin_url = base_url.rstrip('/') + '/administration'
    browser.get(admin_url)
    wait = WebDriverWait(browser, 10)

    # 1. Поле ввода Email
    email_input = wait.until(EC.visibility_of_element_located((By.ID, 'email')))
    assert email_input.is_displayed(), 'Поле ввода Email не найдено'

    # 2. Поле ввода пароля
    password_input = wait.until(EC.visibility_of_element_located((By.ID, 'passwd')))
    assert password_input.is_displayed(), 'Поле ввода пароля не найдено'

    # 3. Кнопка "LOG IN"
    login_btn = wait.until(EC.element_to_be_clickable((By.ID, 'submit_login')))
    assert login_btn.is_displayed(), 'Кнопка "LOG IN" не найдена'

    # 4. Чекбокс "Stay logged in"
    stay_logged_in = wait.until(EC.visibility_of_element_located((By.ID, 'stay_logged_in')))
    assert stay_logged_in.is_displayed(), 'Чекбокс "Stay logged in" не найден'

    # 5. Ссылка "I forgot my password"
    forgot_password = wait.until(EC.visibility_of_element_located((By.XPATH, '//*[contains(text(), "forgot my password")]')))
    assert forgot_password.is_displayed(), 'Ссылка "I forgot my password" не найдена'