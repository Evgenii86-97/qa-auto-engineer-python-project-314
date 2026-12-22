import os

from pages.login_page import LoginPage
from pages.dashboard_page import DashboardPage

def test_successful_login(driver):
    login_page = LoginPage(driver)
    dashboard_page = DashboardPage(driver)

    login_page.open(os.environ["APP_BASE_URL"])
    login_page.login("test_user", "test_password")

    assert dashboard_page.is_opened()

def test_successful_logout(driver):
    login_page = LoginPage(driver)
    dashboard_page = DashboardPage(driver)

    login_page.open(os.environ["APP_BASE_URL"])
    login_page.login("test_user", "test_password")

    assert dashboard_page.is_opened()

    dashboard_page.logout()

    assert login_page.is_opened()
