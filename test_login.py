from selenium.webdriver.common.by import By
import time

def test_p01_login_valid(driver):

    driver.get(
        "https://automationteststore.com/index.php?rt=account/login"
    )

    driver.find_element(
        By.ID,
        "loginFrm_loginname"
    ).send_keys(
        "YOUR_USERNAME"
    )

    driver.find_element(
        By.ID,
        "loginFrm_password"
    ).send_keys(
        "YOUR_PASSWORD"
    )

    driver.find_element(
        By.CSS_SELECTOR,
        "button[title='Login']"
    ).click()

    time.sleep(3)

    assert (
        "account"
        in driver.current_url.lower()
    )

def test_p02_forgot_password(driver):

    driver.get(
        "https://automationteststore.com/index.php?rt=account/login"
    )

    driver.find_element(
        By.LINK_TEXT,
        "Forgot your password?"
    ).click()

    time.sleep(2)

    assert (
        "forgotten/password"
        in driver.current_url
    )

def test_n01_login_without_username(driver):

    driver.get(
        "https://automationteststore.com/index.php?rt=account/login"
    )

    driver.find_element(
        By.ID,
        "loginFrm_password"
    ).send_keys(
        "password123"
    )

    driver.find_element(
        By.CSS_SELECTOR,
        "button[title='Login']"
    ).click()

    time.sleep(2)

    assert (
        "login"
        in driver.current_url.lower()
    )

def test_n02_login_without_password(driver):

    driver.get(
        "https://automationteststore.com/index.php?rt=account/login"
    )

    driver.find_element(
        By.ID,
        "loginFrm_loginname"
    ).send_keys(
        "user123"
    )

    driver.find_element(
        By.CSS_SELECTOR,
        "button[title='Login']"
    ).click()

    time.sleep(2)

    assert (
        "login"
        in driver.current_url.lower()
    )

def test_n03_wrong_password(driver):

    driver.get(
        "https://automationteststore.com/index.php?rt=account/login"
    )

    driver.find_element(
        By.ID,
        "loginFrm_loginname"
    ).send_keys(
        "admin"
    )

    driver.find_element(
        By.ID,
        "loginFrm_password"
    ).send_keys(
        "wrongpassword123"
    )

    driver.find_element(
        By.CSS_SELECTOR,
        "button[title='Login']"
    ).click()

    time.sleep(2)

    page = driver.page_source.lower()

    assert (
        "error" in page
        or
        "incorrect" in page
        or
        "login" in driver.current_url.lower()
    )

def test_n04_unregistered_user(driver):

    driver.get(
        "https://automationteststore.com/index.php?rt=account/login"
    )

    driver.find_element(
        By.ID,
        "loginFrm_loginname"
    ).send_keys(
        "user_not_exist_123456"
    )

    driver.find_element(
        By.ID,
        "loginFrm_password"
    ).send_keys(
        "password123"
    )

    driver.find_element(
        By.CSS_SELECTOR,
        "button[title='Login']"
    ).click()

    time.sleep(2)

    page = driver.page_source.lower()

    assert (
        "error" in page
        or
        "incorrect" in page
        or
        "login" in driver.current_url.lower()
    )