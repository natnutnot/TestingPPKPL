from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import Select
import random
import time

def generate_random_user():

    random_number = random.randint(
        100000,
        999999
    )

    return {
        "firstname": "Natalie",
        "lastname": "Grace",
        "email": f"test{random_number}@gmail.com",
        "telephone": "08123456789",
        "address": "Jl Testing",
        "city": "Banjarmasin",
        "postcode": "70123",
        "username": f"user{random_number}",
        "password": "Password123!"
    }

def fill_register_form(driver):

    user = generate_random_user()

    driver.find_element(
        By.ID,
        "AccountFrm_firstname"
    ).send_keys(user["firstname"])

    driver.find_element(
        By.ID,
        "AccountFrm_lastname"
    ).send_keys(user["lastname"])

    driver.find_element(
        By.ID,
        "AccountFrm_email"
    ).send_keys(user["email"])

    driver.find_element(
        By.ID,
        "AccountFrm_telephone"
    ).send_keys(user["telephone"])

    driver.find_element(
        By.ID,
        "AccountFrm_address_1"
    ).send_keys(user["address"])

    driver.find_element(
        By.ID,
        "AccountFrm_city"
    ).send_keys(user["city"])

    Select(
        driver.find_element(
            By.ID,
            "AccountFrm_country_id"
        )
    ).select_by_visible_text(
        "Indonesia"
    )

    time.sleep(2)

    Select(
        driver.find_element(
            By.ID,
            "AccountFrm_zone_id"
        )
    ).select_by_index(1)

    driver.find_element(
        By.ID,
        "AccountFrm_postcode"
    ).send_keys(user["postcode"])

    driver.find_element(
        By.ID,
        "AccountFrm_loginname"
    ).send_keys(user["username"])

    driver.find_element(
        By.ID,
        "AccountFrm_password"
    ).send_keys(user["password"])

    driver.find_element(
        By.ID,
        "AccountFrm_confirm"
    ).send_keys(user["password"])

    return user

def test_p03_register_valid(driver):

    driver.get(
        "https://automationteststore.com/index.php?rt=account/create"
    )

    fill_register_form(driver)

    driver.find_element(
        By.ID,
        "AccountFrm_newsletter1"
    ).click()

    driver.find_element(
        By.ID,
        "AccountFrm_agree"
    ).click()

    driver.find_element(
        By.CSS_SELECTOR,
        "button[title='Continue']"
    ).click()

    time.sleep(3)

    assert (
        "success" in driver.page_source.lower()
        or
        "account" in driver.current_url.lower()
    )

def test_p04_newsletter_yes(driver):

    driver.get(
        "https://automationteststore.com/index.php?rt=account/create"
    )

    fill_register_form(driver)

    newsletter = driver.find_element(
        By.ID,
        "AccountFrm_newsletter1"
    )

    newsletter.click()

    assert newsletter.is_selected()

def test_p05_newsletter_no(driver):

    driver.get(
        "https://automationteststore.com/index.php?rt=account/create"
    )

    newsletter = driver.find_element(
        By.ID,
        "AccountFrm_newsletter0"
    )

    newsletter.click()

    assert newsletter.is_selected()

def test_n05_firstname_empty(driver):

    driver.get(
        "https://automationteststore.com/index.php?rt=account/create"
    )

    fill_register_form(driver)

    firstname = driver.find_element(
        By.ID,
        "AccountFrm_firstname"
    )

    firstname.clear()

    driver.find_element(
        By.ID,
        "AccountFrm_agree"
    ).click()

    driver.find_element(
        By.CSS_SELECTOR,
        "button[title='Continue']"
    ).click()

    assert "first name" in driver.page_source.lower()

def test_n06_lastname_empty(driver):

    driver.get(
        "https://automationteststore.com/index.php?rt=account/create"
    )

    fill_register_form(driver)

    lastname = driver.find_element(
        By.ID,
        "AccountFrm_lastname"
    )

    lastname.clear()

    driver.find_element(
        By.ID,
        "AccountFrm_agree"
    ).click()

    driver.find_element(
        By.CSS_SELECTOR,
        "button[title='Continue']"
    ).click()

    # Harus tetap di halaman register
    assert (
        "create"
        in driver.current_url.lower()
        or
        "account/create"
        in driver.current_url.lower()
    )

def test_n07_email_empty(driver):

    driver.get(
        "https://automationteststore.com/index.php?rt=account/create"
    )

    fill_register_form(driver)

    email = driver.find_element(
        By.ID,
        "AccountFrm_email"
    )

    email.clear()

    driver.find_element(
        By.ID,
        "AccountFrm_agree"
    ).click()

    driver.find_element(
        By.CSS_SELECTOR,
        "button[title='Continue']"
    ).click()

    time.sleep(2)

    page = driver.page_source.lower()

    assert (
        "email" in page
        or
        "required" in page
        or
        "invalid" in page
    )

def test_n08_invalid_email(driver):

    driver.get(
        "https://automationteststore.com/index.php?rt=account/create"
    )

    fill_register_form(driver)

    email = driver.find_element(
        By.ID,
        "AccountFrm_email"
    )

    email.clear()
    email.send_keys("@@@")

    driver.find_element(
        By.ID,
        "AccountFrm_agree"
    ).click()

    driver.find_element(
        By.CSS_SELECTOR,
        "button[title='Continue']"
    ).click()

    time.sleep(2)

    assert (
        "account/success"
        not in driver.current_url.lower()
    )

def test_n09_password_mismatch(driver):

    driver.get(
        "https://automationteststore.com/index.php?rt=account/create"
    )

    fill_register_form(driver)

    confirm = driver.find_element(
        By.ID,
        "AccountFrm_confirm"
    )

    confirm.clear()
    confirm.send_keys("Different123")

    driver.find_element(
        By.ID,
        "AccountFrm_agree"
    ).click()

    driver.find_element(
        By.CSS_SELECTOR,
        "button[title='Continue']"
    ).click()

    assert "password" in driver.page_source.lower()

def test_n10_without_privacy_policy(driver):

    driver.get(
        "https://automationteststore.com/index.php?rt=account/create"
    )

    fill_register_form(driver)

    # JANGAN klik checkbox privacy policy

    driver.find_element(
        By.CSS_SELECTOR,
        "button[title='Continue']"
    ).click()

    time.sleep(2)

    page = driver.page_source.lower()

    assert (
        "privacy" in page
        or
        "agree" in page
        or
        "warning" in page
    )

