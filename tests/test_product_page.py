import pytest
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


@pytest.mark.ui
def test_product_page_elements(browser, base_url):
    """Проверка наличия элементов на странице товара PrestaShop."""
    product_url = base_url.rstrip('/') + '/men/1-1-hummingbird-printed-t-shirt.html'
    browser.get(product_url)
    wait = WebDriverWait(browser, 10)

    # 1. Название товара (проверяем без учёта регистра)
    product_title = wait.until(EC.visibility_of_element_located((By.TAG_NAME, 'h1')))
    assert product_title.is_displayed(), 'Название товара не найдено'
    assert 'hummingbird' in product_title.text.lower() or 'printed' in product_title.text.lower(), \
        'Название товара не соответствует ожидаемому'

    # 2. Цена товара
    price = wait.until(EC.visibility_of_element_located((By.CSS_SELECTOR, '.current-price')))
    assert price.is_displayed(), 'Цена товара не отображается'

    # 3. Кнопка 'Add to cart'
    add_to_cart_btn = wait.until(EC.element_to_be_clickable((By.ID, 'add-to-cart-or-refresh')))
    assert add_to_cart_btn.is_displayed(), 'Кнопка добавления в корзину не найдена'

    # 4. Количество товара
    quantity_input = wait.until(EC.visibility_of_element_located((By.ID, 'quantity_wanted')))
    assert quantity_input.is_displayed(), 'Поле ввода количества не найдено'

    # 5. Вкладка 'Description'
    description_tab = wait.until(EC.element_to_be_clickable((By.CSS_SELECTOR, 'a[data-toggle="tab"][role="tab"]')))
    assert description_tab.is_displayed(), 'Вкладка описания товара не найдена'