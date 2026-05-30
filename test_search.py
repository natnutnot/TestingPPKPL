from selenium.webdriver.common.by import By
import time

def test_p06_search_full_product(driver):

    driver.get(
        "https://automationteststore.com/"
    )

    driver.find_element(
        By.ID,
        "filter_keyword"
    ).send_keys(
        "Benefit Bella Bamba"
    )

    driver.find_element(
        By.CSS_SELECTOR,
        ".button-in-search"
    ).click()

    time.sleep(2)

    assert (
        "benefit"
        in driver.page_source.lower()
    )

def test_p07_search_partial_name(driver):

    driver.get(
        "https://automationteststore.com/"
    )

    driver.find_element(
        By.ID,
        "filter_keyword"
    ).send_keys(
        "Bella"
    )

    driver.find_element(
        By.CSS_SELECTOR,
        ".button-in-search"
    ).click()

    time.sleep(2)

    assert (
        "bella"
        in driver.page_source.lower()
    )

def test_p08_search_lowercase(driver):

    driver.get(
        "https://automationteststore.com/"
    )

    driver.find_element(
        By.ID,
        "filter_keyword"
    ).send_keys(
        "makeup"
    )

    driver.find_element(
        By.CSS_SELECTOR,
        ".button-in-search"
    ).click()

    time.sleep(2)

    assert (
        "makeup"
        in driver.page_source.lower()
    )

def test_p09_search_uppercase(driver):

    driver.get(
        "https://automationteststore.com/"
    )

    driver.find_element(
        By.ID,
        "filter_keyword"
    ).send_keys(
        "MAKEUP"
    )

    driver.find_element(
        By.CSS_SELECTOR,
        ".button-in-search"
    ).click()

    time.sleep(2)

    assert (
        "makeup"
        in driver.page_source.lower()
    )

def test_p10_search_makeup_category(driver):

    driver.get(
        "https://automationteststore.com/"
    )

    driver.find_element(
        By.ID,
        "filter_keyword"
    ).click()

    time.sleep(1)

    driver.find_element(
        By.ID,
        "category_36"
    ).click()

    time.sleep(2)

    assert (
        "makeup"
        in driver.page_source.lower()
    )

def test_n11_product_not_found(driver):

    driver.get(
        "https://automationteststore.com/"
    )

    driver.find_element(
        By.ID,
        "filter_keyword"
    ).send_keys(
        "abcdefghxyz123456"
    )

    driver.find_element(
        By.CSS_SELECTOR,
        ".button-in-search"
    ).click()

    time.sleep(2)

    page = driver.page_source.lower()

    assert (
        "no products" in page
        or
        "search criteria" in page
        or
        "there is no product" in page
    )

def test_n12_random_characters(driver):

    driver.get(
        "https://automationteststore.com/"
    )

    driver.find_element(
        By.ID,
        "filter_keyword"
    ).send_keys(
        "@#$%^&*"
    )

    driver.find_element(
        By.CSS_SELECTOR,
        ".button-in-search"
    ).click()

    time.sleep(2)

    assert (
        "search"
        in driver.page_source.lower()
    )

def test_n13_empty_search(driver):

    driver.get(
        "https://automationteststore.com/"
    )

    driver.find_element(
        By.CSS_SELECTOR,
        ".button-in-search"
    ).click()

    time.sleep(2)

    assert (
        "search"
        in driver.page_source.lower()
    )