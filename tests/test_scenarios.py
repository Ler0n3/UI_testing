import pytest
import random
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class TestScenarios:

    @pytest.mark.scenario
    def test_admin_login_logout(self, browser, base_url):
        """3.1: Логин-разлогин в админку PrestaShop."""
        admin_url = base_url.rstrip('/') + '/administration'
        browser.get(admin_url)
        wait = WebDriverWait(browser, 10)

        # Логин
        email = wait.until(EC.visibility_of_element_located((By.ID, 'email')))
        password = browser.find_element(By.ID, 'passwd')
        email.send_keys('admin@example.com')
        password.send_keys('Admin123!')
        browser.find_element(By.ID, 'submit_login').click()

        # Проверка успешного входа
        dashboard = wait.until(EC.visibility_of_element_located((By.CSS_SELECTOR, '.page-sidebar')))
        assert dashboard.is_displayed(), 'Не удалось войти в админку'

        # Выход: кликаем на аватар
        user_menu = wait.until(EC.element_to_be_clickable((By.ID, 'header_employee_box')))
        user_menu.click()

        # Ждём появления меню и кликаем на 'Sign out'
        logout_btn = wait.until(EC.element_to_be_clickable((By.ID, 'header_logout')))
        logout_btn.click()

        # Проверка выхода — ждём появления формы логина
        login_form = wait.until(EC.visibility_of_element_located((By.ID, 'email')))
        assert login_form.is_displayed(), 'Не удалось выйти из админки'

    @pytest.mark.scenario
    def test_add_random_product_to_cart(self, browser, base_url):
        """3.2: Добавление случайного товара с главной страницы PrestaShop."""
        browser.get(base_url)
        wait = WebDriverWait(browser, 15)

        # Находим все товары на главной
        products = wait.until(EC.presence_of_all_elements_located((By.CSS_SELECTOR, '.product-miniature')))
        assert len(products) > 0, 'На главной странице нет товаров'

        # Выбираем случайный товар
        random_product = random.choice(products)
        product_link = random_product.find_element(By.CSS_SELECTOR, 'a')
        product_name = product_link.text

        # Кликаем на товар и переходим в карточку
        product_link.click()
        wait.until(EC.visibility_of_element_located((By.TAG_NAME, 'h1')))

        # Кликаем на кнопку 'Add to cart'
        add_to_cart_btn = wait.until(EC.element_to_be_clickable(
            (By.CSS_SELECTOR, 'button[data-button-action="add-to-cart"]')
        ))
        add_to_cart_btn.click()

        # Ждём появления всплывающего окна
        modal_title = wait.until(EC.visibility_of_element_located(
            (By.XPATH, '//h4[contains(text(), "Product successfully added")]')
        ))
        assert modal_title.is_displayed(), 'Всплывающее окно не появилось'

        # Ищем кнопку 'Continue shopping' по тексту
        continue_btn = wait.until(EC.element_to_be_clickable(
            (By.XPATH, '//button[contains(text(), "Continue shopping")]')
        ))
        continue_btn.click()

        # Ждём, пока окно закроется
        wait.until(EC.invisibility_of_element_located(
            (By.XPATH, '//h4[contains(text(), "Product successfully added")]')
        ))

        # Проверяем, что счётчик корзины обновился
        cart_counter = wait.until(EC.visibility_of_element_located(
            (By.CSS_SELECTOR, '.cart-products-count')
        ))
        assert '1' in cart_counter.text, f'Счётчик корзины не обновился: {cart_counter.text}'

        # Открываем корзину
        cart_link = wait.until(EC.element_to_be_clickable(
            (By.CSS_SELECTOR, '#_desktop_cart a[href*="cart?action=show"]')
        ))
        cart_link.click()

        # Проверяем, что товар появился в корзине
        cart_product = wait.until(EC.visibility_of_element_located(
            (By.CSS_SELECTOR, '.cart-item .product-line-info a.label')
        ))
        assert product_name in cart_product.text, 'Добавленный товар не отображается в корзине'

    @pytest.mark.scenario
    def test_currency_change_on_home_page(self, browser, base_url):
        """3.3: Смена валюты на главной странице PrestaShop."""
        browser.get(base_url)
        wait = WebDriverWait(browser, 10)

        def get_first_product_price():
            first_product = wait.until(EC.visibility_of_element_located((By.CSS_SELECTOR, '.product-miniature')))
            price_element = first_product.find_element(By.CSS_SELECTOR, '.price')
            return price_element.text

        # Получаем цену в валюте по умолчанию (EUR)
        default_price = get_first_product_price()
        assert '€' in default_price, 'Цена по умолчанию не в EUR'

        # Находим селектор валюты и кликаем
        currency_selector = wait.until(EC.element_to_be_clickable(
            (By.CSS_SELECTOR, '#_desktop_currency_selector button.btn-unstyle')
        ))
        currency_selector.click()

        # Выбираем USD
        usd_option = wait.until(EC.element_to_be_clickable(
            (By.XPATH, '//a[contains(@href, "id_currency=2")]')
        ))
        usd_option.click()

        # Ждём обновления страницы
        wait.until(EC.invisibility_of_element_located((By.CSS_SELECTOR, '.currency-loading')))

        # Получаем новую цену и проверяем, что валюта изменилась
        new_price = get_first_product_price()
        assert '$' in new_price, 'Цена не изменилась на USD'
        assert default_price != new_price, 'Цены в разной валюте совпадают'

    @pytest.mark.scenario
    def test_currency_change_on_catalog_page(self, browser, base_url):
        """3.4: Смена валюты на странице каталога PrestaShop."""
        catalog_url = base_url.rstrip('/') + '/men/1-1-hummingbird-printed-t-shirt.html'
        browser.get(catalog_url)
        wait = WebDriverWait(browser, 10)

        def get_product_price():
            # Цена в карточке товара
            price_element = wait.until(EC.visibility_of_element_located(
                (By.CSS_SELECTOR, '.current-price-value')
            ))
            return price_element.text

        # Получаем цену в валюте по умолчанию (EUR)
        default_price = get_product_price()
        assert '€' in default_price, 'Цена по умолчанию не в EUR'

        # Находим селектор валюты и кликаем
        currency_selector = wait.until(EC.element_to_be_clickable(
            (By.CSS_SELECTOR, '#_desktop_currency_selector button.btn-unstyle')
        ))
        currency_selector.click()

        # Выбираем USD
        usd_option = wait.until(EC.element_to_be_clickable(
            (By.XPATH, '//a[contains(@href, "id_currency=2")]')
        ))
        usd_option.click()

        # Ждём обновления страницы
        wait.until(EC.invisibility_of_element_located((By.CSS_SELECTOR, '.currency-loading')))

        # Получаем новую цену и проверяем, что валюта изменилась
        new_price = get_product_price()
        assert '$' in new_price, 'Цена не изменилась на USD'
        assert default_price != new_price, 'Цены в разной валюте совпадают'