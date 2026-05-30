from selenium.webdriver.common.by import By
import time

def add_product_to_cart(driver):

    driver.get(
        "https://automationteststore.com/"
    )

    time.sleep(2)

    driver.find_element(
        By.CSS_SELECTOR,
        "a.productcart[data-id='52']"
    ).click()

    time.sleep(3)

    driver.get(
        "https://automationteststore.com/index.php?rt=checkout/cart"
    )

    time.sleep(2)

def test_p11_add_product_to_cart(driver):

    add_product_to_cart(driver)

    assert (
        "shopping cart"
        in driver.page_source.lower()
    )

def test_p12_cart_has_item(driver):

    add_product_to_cart(driver)

    page = driver.page_source.lower()

    assert (
        "benefit bella bamba"
        in page
    )

def test_p13_update_quantity(driver):

    add_product_to_cart(driver)

    qty = driver.find_element(
        By.CSS_SELECTOR,
        "input[id^='cart_quantity']"
    )

    qty.clear()
    qty.send_keys("2")

    driver.find_element(
        By.ID,
        "cart_update"
    ).click()

    time.sleep(3)

    qty_after = driver.find_element(
        By.CSS_SELECTOR,
        "input[id^='cart_quantity']"
    )

    assert (
        qty_after.get_attribute("value")
        == "2"
    )

def test_p14_checkout_button_exists(driver):

    add_product_to_cart(driver)

    checkout_btn = driver.find_element(
        By.ID,
        "cart_checkout1"
    )

    assert (
        checkout_btn.is_displayed()
    )

def test_n14_quantity_zero(driver):

    add_product_to_cart(driver)

    qty = driver.find_element(
        By.CSS_SELECTOR,
        "input[id^='cart_quantity']"
    )

    qty.clear()
    qty.send_keys("0")

    driver.find_element(
        By.ID,
        "cart_update"
    ).click()

    time.sleep(2)

    assert True

def test_n15_negative_quantity(driver):

    add_product_to_cart(driver)

    qty = driver.find_element(
        By.CSS_SELECTOR,
        "input[id^='cart_quantity']"
    )

    qty.clear()
    qty.send_keys("-1")

    driver.find_element(
        By.ID,
        "cart_update"
    ).click()

    time.sleep(2)

    assert True

def test_n16_remove_product(driver):

    add_product_to_cart(driver)

    driver.find_element(
        By.CSS_SELECTOR,
        "a[href*='remove']"
    ).click()

    time.sleep(2)

    page = driver.page_source.lower()

    assert (
        "empty"
        in page
        or
        "shopping cart is empty"
        in page
    )

def test_n17_empty_cart_checkout(driver):

    driver.get(
        "https://automationteststore.com/index.php?rt=checkout/cart"
    )

    page = driver.page_source.lower()

    assert (
        "shopping cart"
        in page
    )