from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

class UsersPage:
    EMAIL_INPUT = (By.NAME, "email")
    FIRST_NAME_INPUT = (By.NAME, "firstName")
    LAST_NAME_INPUT = (By.NAME, "lastName")
    SAVE_BUTTON = (By.CSS_SELECTOR, "button[aria-label='Save']")
    DELETE_BUTTON = (By.CSS_SELECTOR, "button[aria-label='Delete']")

    TABLE = (By.CSS_SELECTOR, "table.MuiTable-root")
    TABLE_ROWS = (By.CSS_SELECTOR, "tbody tr")

    SELECT_ALL_CHECKBOX = (
        By.CSS_SELECTOR,
        "input[aria-label='Select all']"
    )
    BULK_DELETE_BUTTON = (
        By.CSS_SELECTOR,
        "button[aria-label='Delete']"
    )

    CREATE_LINK = (By.CSS_SELECTOR, "a[href='#/users/create']")
    USERS_LINK = (By.CSS_SELECTOR, "a[href='#/users']")

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)

    def open(self, base_url):
        self.driver.get(base_url.rstrip("/") + "/#/users")
        self.wait.until(
            EC.presence_of_element_located(self.TABLE)
        )

    def get_users(self):
        return self.driver.find_elements(*self.TABLE_ROWS)

    def get_user_row(self, email):
        return self.wait.until(
            EC.presence_of_element_located(
                (
                    By.XPATH,
                    f"//tbody/tr[.//td[contains(@class, 'column-email') "
                    f"and normalize-space()='{email}']]"
                )
            )
        )

    def open_create_form(self):
        self.wait.until(
            EC.element_to_be_clickable(self.CREATE_LINK)
        ).click()

        self.wait.until(
            EC.visibility_of_element_located(self.EMAIL_INPUT)
        )

    def fill_form(self, email, first_name, last_name):
        fields = [
            (self.EMAIL_INPUT, email),
            (self.FIRST_NAME_INPUT, first_name),
            (self.LAST_NAME_INPUT, last_name),
        ]

        for locator, value in fields:
            field = self.wait.until(
                EC.visibility_of_element_located(locator)
            )
            field.click()
            field.send_keys(Keys.CONTROL, "a")
            field.send_keys(Keys.BACKSPACE)
            field.send_keys(value)

    def save(self):
        self.wait.until(
            EC.element_to_be_clickable(self.SAVE_BUTTON)
        ).click()

    def create_user(self, email, first_name, last_name):
        self.open_create_form()
        self.fill_form(email, first_name, last_name)
        self.save()

        self.wait.until(
            EC.url_contains("/#/users/")
        )

        self.wait.until(
            EC.element_to_be_clickable(self.USERS_LINK)
        ).click()

        self.wait.until(
            EC.presence_of_element_located(self.TABLE)
        )

        self.get_user_row(email)

    def open_user(self, email):
        self.get_user_row(email).click()

        self.wait.until(
            EC.visibility_of_element_located(self.EMAIL_INPUT)
        )

    def delete_user(self, email):
        delete_button = self.wait.until(
            EC.element_to_be_clickable(self.DELETE_BUTTON)
        )
        delete_button.click()

        self.wait.until(
            lambda driver: driver.current_url.rstrip("/").endswith(
                "/#/users"
            )
        )

        self.wait.until(
            EC.presence_of_element_located(self.TABLE)
        )

        self.wait.until(
            lambda driver: not self.is_user_present(email)
        )

    def select_all_users(self):
        checkbox = self.wait.until(
            EC.presence_of_element_located(self.SELECT_ALL_CHECKBOX)
        )

        if not checkbox.is_selected():
            checkbox_button = checkbox.find_element(
                By.XPATH,
                "./ancestor::span[contains(@class, 'MuiCheckbox-root')]"
            )
            checkbox_button.click()

        self.wait.until(
            lambda driver: checkbox.is_selected()
        )

        self.wait.until(
            EC.element_to_be_clickable(self.BULK_DELETE_BUTTON)
        )

    def delete_selected_users(self):
        delete_button = self.wait.until(
            EC.element_to_be_clickable(self.BULK_DELETE_BUTTON)
        )
        delete_button.click()

        self.wait.until(
            lambda driver: len(self.get_users()) == 0
        )

    def is_email_invalid(self):
        email_input = self.driver.find_element(*self.EMAIL_INPUT)
        return email_input.get_attribute("aria-invalid") == "true"

    def get_table_headers(self):
        headers = self.driver.find_elements(
            By.CSS_SELECTOR,
            "thead th"
        )
        return [header.text.strip() for header in headers]

    def is_user_present(self, email):
        return len(
            self.driver.find_elements(
                By.XPATH,
                f"//tbody/tr[.//td[contains(@class, 'column-email') "
                f"and normalize-space()='{email}']]"
            )
        ) > 0

    def get_user_data(self, email):
        row = self.get_user_row(email)
        return {
            "email": row.find_element(
                By.CSS_SELECTOR, "td.column-email"
            ).text,
            "first_name": row.find_element(
                By.CSS_SELECTOR, "td.column-firstName"
            ).text,
            "last_name": row.find_element(
                By.CSS_SELECTOR, "td.column-lastName"
            ).text,
        }
