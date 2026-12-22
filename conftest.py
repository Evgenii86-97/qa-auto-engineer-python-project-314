import os

import pytest
from selenium import webdriver
from selenium.webdriver.edge.options import Options

from pages.login_page import LoginPage

@pytest.fixture
def driver():
    options = Options()
    options.add_argument("--headless=new")
    options.add_argument("--no-sandbox")
    options.add_argument("--disable-dev-shm-usage")

    browser = webdriver.Edge(options=options)

    try:
        yield browser
    finally:
        browser.quit()

@pytest.fixture
def authenticated_driver(driver):
    login_page = LoginPage(driver)
    login_page.open(os.environ["APP_BASE_URL"])
    login_page.login("test_user", "test_password")

    return driver
