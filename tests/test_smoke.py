import os

from selenium.webdriver.common.by import By

def test_smoke(driver):
    driver.get(os.environ["APP_BASE_URL"])

    assert driver.title == "Task manager"

    page_text = driver.find_element(By.TAG_NAME, "body").text

    assert "Username" in page_text
    assert "Password" in page_text

    inputs = driver.find_elements(By.TAG_NAME, "input")
    assert len(inputs) >= 2

    sign_in_button = driver.find_element(
        By.XPATH,
        "//button[contains(., 'Sign in')]"
    )

    assert sign_in_button.is_displayed()
