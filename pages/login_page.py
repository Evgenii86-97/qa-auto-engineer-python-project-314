from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

class LoginPage:
    USERNAME_INPUT = (By.NAME, "username")
    PASSWORD_INPUT = (By.NAME, "password")
    SIGN_IN_BUTTON = (By.XPATH, "//button[contains(., 'Sign in')]")
    SNACKBAR_MESSAGE = (By.CSS_SELECTOR, ".MuiSnackbarContent-message")

    def __init__(self, driver):
        self.driver = driver

    def open(self, base_url):
        self.driver.get(base_url)

    def login(self, username, password):
        self.driver.find_element(*self.USERNAME_INPUT).send_keys(username)
        self.driver.find_element(*self.PASSWORD_INPUT).send_keys(password)

        wait = WebDriverWait(self.driver, 10)

        wait.until(
            EC.invisibility_of_element_located(self.SNACKBAR_MESSAGE)
        )

        sign_in_button = wait.until(
            EC.element_to_be_clickable(self.SIGN_IN_BUTTON)
        )
        sign_in_button.click()

    def is_opened(self):
        return WebDriverWait(self.driver, 10).until(
            EC.visibility_of_element_located(self.USERNAME_INPUT)
        )
