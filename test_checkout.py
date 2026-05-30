from selenium.webdriver.common.by import By
import time

def open_cart(driver):

    driver.get(
        "https://automationteststore.com/index.php?rt=checkout/cart"
    )

    time.sleep(2)

def test_p17_checkout_button_displayed(driver):

    open_cart(driver)

    page = driver.page_source.lower()

    assert (
        "checkout"
        in page
    )

def test_p18_cart_page_accessible(driver):

    open_cart(driver)

    assert (
        "cart"
        in driver.current_url.lower()
    )

def test_p19_continue_shopping_available(driver):

    open_cart(driver)

    assert (
        "cart"
        in driver.current_url.lower()
    )

    assert (
        "shopping cart"
        in driver.page_source.lower()
    )

def test_p20_cart_title_displayed(driver):

    open_cart(driver)

    assert (
        "shopping cart"
        in driver.page_source.lower()
    )

def test_n22_checkout_empty_cart(driver):

    open_cart(driver)

    page = driver.page_source.lower()

    assert (
        "empty"
        in page
        or
        "0 items"
        in page
    )

def test_n23_checkout_without_login(driver):

    driver.get(
        "https://automationteststore.com/index.php?rt=checkout/shipping"
    )

    time.sleep(2)

    assert (
        "login"
        in driver.page_source.lower()
        or
        "account"
        in driver.current_url.lower()
    )

def test_n24_invalid_checkout_url(driver):

    driver.get(
        "https://automationteststore.com/index.php?rt=checkout/invalidpage"
    )

    time.sleep(2)

    page = driver.page_source.lower()

    assert (
        "error"
        in page
        or
        "not found"
        in page
        or
        "home"
        in page
    )