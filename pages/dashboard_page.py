from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

class DashboardPage:
    PROFILE_BUTTON = (By.CSS_SELECTOR, "button[aria-label='Profile']")
    LOGOUT_BUTTON = (By.CSS_SELECTOR, "li.logout")
    DASHBOARD_TITLE = (By.ID, "react-admin-title")

    def __init__(self, driver):
        self.driver = driver

    def is_opened(self):
        return WebDriverWait(self.driver, 10).until(
            EC.visibility_of_element_located(self.DASHBOARD_TITLE)
        )

    def logout(self):
        wait = WebDriverWait(self.driver, 10)

        profile_button = wait.until(
            EC.element_to_be_clickable(self.PROFILE_BUTTON)
        )
        profile_button.click()

        logout_button = wait.until(
            EC.element_to_be_clickable(self.LOGOUT_BUTTON)
        )
        logout_button.click()

    def is_logged_out(self):
        return WebDriverWait(self.driver, 10).until(
            EC.visibility_of_element_located(
                (By.NAME, "username")
            )
        )
