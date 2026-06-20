import pytest
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


@pytest.mark.ui
def test_catalog_page_elements(browser, base_url):
    """Проверка наличия элементов на странице каталога PrestaShop."""
    catalog_url = base_url.rstrip('/') + '/men/1-1-hummingbird-printed-t-shirt.html'
    browser.get(catalog_url)
    wait = WebDriverWait(browser, 10)

    # 1. Заголовок категории (проверяем без учёта регистра)
    category_title = wait.until(EC.visibility_of_element_located((By.TAG_NAME, 'h1')))
    assert category_title.is_displayed(), 'Заголовок категории не отображается'
    assert "hummingbird" in category_title.text.lower() or 'printed' in category_title.text.lower(), \
        'Заголовок не соответствует ожидаемому'

    # 2. Цена товара
    price = wait.until(EC.visibility_of_element_located((By.CSS_SELECTOR, '.current-price')))
    assert price.is_displayed(), 'Цена товара не отображается'

    # 3. Контейнер товара
    product_container = wait.until(EC.visibility_of_element_located((By.ID, 'main')))
    assert product_container.is_displayed(), 'Контейнер товара не отображается'

    # 4. Кнопка "Add to cart"
    add_to_cart_btn = wait.until(EC.element_to_be_clickable((By.ID, 'add-to-cart-or-refresh')))
    assert add_to_cart_btn.is_displayed(), "Кнопка добавления в корзину не найдена"

    # 5. Количество товара
    quantity_input = wait.until(EC.visibility_of_element_located((By.ID, 'quantity_wanted')))
    assert quantity_input.is_displayed(), 'Поле ввода количества не найдено'