from selenium.webdriver.common.by import By
import time

def open_contact_page(driver):

    driver.get(
        "https://automationteststore.com/index.php?rt=content/contact"
    )

    time.sleep(2)

def test_p15_contact_valid(driver):

    open_contact_page(driver)

    driver.find_element(
        By.ID,
        "ContactUsFrm_first_name"
    ).send_keys(
        "Natalie"
    )

    driver.find_element(
        By.ID,
        "ContactUsFrm_email"
    ).send_keys(
        "natalie@gmail.com"
    )

    driver.find_element(
        By.ID,
        "ContactUsFrm_enquiry"
    ).send_keys(
        "This is automation testing enquiry."
    )

    driver.find_element(
        By.CSS_SELECTOR,
        "button[title='Submit']"
    ).click()

    time.sleep(3)

    assert (
        "success"
        in driver.page_source.lower()
        or
        "thank"
        in driver.page_source.lower()
    )

def test_p16_contact_long_message(driver):

    open_contact_page(driver)

    driver.find_element(
        By.ID,
        "ContactUsFrm_first_name"
    ).send_keys(
        "Natalie"
    )

    driver.find_element(
        By.ID,
        "ContactUsFrm_email"
    ).send_keys(
        "natalie@gmail.com"
    )

    driver.find_element(
        By.ID,
        "ContactUsFrm_enquiry"
    ).send_keys(
        "This is a very long message used for automation testing purposes. "
        * 5
    )

    assert (
        driver.find_element(
            By.ID,
            "ContactUsFrm_enquiry"
        ).is_displayed()
    )

def test_n18_empty_name(driver):

    open_contact_page(driver)

    driver.find_element(
        By.ID,
        "ContactUsFrm_email"
    ).send_keys(
        "natalie@gmail.com"
    )

    driver.find_element(
        By.ID,
        "ContactUsFrm_enquiry"
    ).send_keys(
        "Testing enquiry"
    )

    driver.find_element(
        By.CSS_SELECTOR,
        "button[title='Submit']"
    ).click()

    time.sleep(2)

    assert (
        "first name"
        in driver.page_source.lower()
    )

def test_n19_empty_email(driver):

    open_contact_page(driver)

    driver.find_element(
        By.ID,
        "ContactUsFrm_first_name"
    ).send_keys(
        "Natalie"
    )

    driver.find_element(
        By.ID,
        "ContactUsFrm_enquiry"
    ).send_keys(
        "Testing enquiry"
    )

    driver.find_element(
        By.CSS_SELECTOR,
        "button[title='Submit']"
    ).click()

    time.sleep(2)

    assert (
        "email"
        in driver.page_source.lower()
    )

def test_n20_invalid_email(driver):

    open_contact_page(driver)

    driver.find_element(
        By.ID,
        "ContactUsFrm_first_name"
    ).send_keys(
        "Natalie"
    )

    driver.find_element(
        By.ID,
        "ContactUsFrm_email"
    ).send_keys(
        "abc.com"
    )

    driver.find_element(
        By.ID,
        "ContactUsFrm_enquiry"
    ).send_keys(
        "Testing enquiry"
    )

    driver.find_element(
        By.CSS_SELECTOR,
        "button[title='Submit']"
    ).click()

    time.sleep(2)

    assert (
        "email"
        in driver.page_source.lower()
    )

def test_n21_empty_enquiry(driver):

    open_contact_page(driver)

    driver.find_element(
        By.ID,
        "ContactUsFrm_first_name"
    ).send_keys(
        "Natalie"
    )

    driver.find_element(
        By.ID,
        "ContactUsFrm_email"
    ).send_keys(
        "natalie@gmail.com"
    )

    driver.find_element(
        By.CSS_SELECTOR,
        "button[title='Submit']"
    ).click()

    time.sleep(2)

    assert (
        "enquiry"
        in driver.page_source.lower()
    )