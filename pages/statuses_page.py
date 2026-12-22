from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

class StatusesPage:
    NAME_INPUT = (By.NAME, "name")
    SLUG_INPUT = (By.NAME, "slug")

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

    CREATE_LINK = (
        By.CSS_SELECTOR,
        "a[href='#/task_statuses/create']"
    )
    STATUSES_LINK = (
        By.CSS_SELECTOR,
        "a[href='#/task_statuses']"
    )

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 15)

    def open(self, base_url):
        self.driver.get(
            base_url.rstrip("/") + "/#/task_statuses"
        )
        self.wait.until(
            EC.presence_of_element_located(self.TABLE)
        )

    def get_statuses(self):
        return self.driver.find_elements(*self.TABLE_ROWS)

    def get_status_row(self, name):
        return self.wait.until(
            EC.presence_of_element_located(
                (
                    By.XPATH,
                    "//tbody/tr[.//td[contains(@class, 'column-name') "
                    f"and normalize-space()='{name}']]"
                )
            )
        )

    def is_status_present(self, name):
        return len(
            self.driver.find_elements(
                By.XPATH,
                "//tbody/tr[.//td[contains(@class, 'column-name') "
                f"and normalize-space()='{name}']]"
            )
        ) > 0

    def get_status_data(self, name):
        row = self.get_status_row(name)

        return {
            "name": row.find_element(
                By.CSS_SELECTOR, "td.column-name"
            ).text,
            "slug": row.find_element(
                By.CSS_SELECTOR, "td.column-slug"
            ).text,
        }

    def get_table_headers(self):
        headers = self.driver.find_elements(
            By.CSS_SELECTOR, "thead th"
        )
        return [header.text.strip() for header in headers]

    def open_create_form(self):
        self.wait.until(
            EC.element_to_be_clickable(self.CREATE_LINK)
        ).click()

        self.wait.until(
            EC.visibility_of_element_located(self.NAME_INPUT)
        )

    def fill_form(self, name, slug):
        fields = [
            (self.NAME_INPUT, name),
            (self.SLUG_INPUT, slug),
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

    def create_status(self, name, slug):
        self.open_create_form()
        self.fill_form(name, slug)
        self.save()

        self.wait.until(
            EC.element_to_be_clickable(self.STATUSES_LINK)
        ).click()

        self.wait.until(
            EC.presence_of_element_located(self.TABLE)
        )

        self.get_status_row(name)

    def open_status(self, name):
        row = self.get_status_row(name)

        name_cell = row.find_element(
            By.CSS_SELECTOR,
            "td.column-name"
        )

        self.driver.execute_script(
            "arguments[0].scrollIntoView({block: 'center'});",
            name_cell
        )

        self.wait.until(
            EC.element_to_be_clickable(
                (
                    By.XPATH,
                    "//tbody/tr[.//td[contains(@class, 'column-name') "
                    f"and normalize-space()='{name}']]"
                    "/td[contains(@class, 'column-name')]"
                )
            )
        ).click()

        self.wait.until(
            EC.visibility_of_element_located(self.NAME_INPUT)
        )

    def edit_status(self, old_name, new_name, new_slug):
        self.open_status(old_name)
        self.fill_form(new_name, new_slug)
        self.save()

        self.wait.until(
            EC.element_to_be_clickable(self.STATUSES_LINK)
        ).click()

        self.wait.until(
            EC.presence_of_element_located(self.TABLE)
        )

        self.get_status_row(new_name)

    def delete_status(self, name):
        self.open_status(name)

        self.wait.until(
            EC.element_to_be_clickable(self.DELETE_BUTTON)
        ).click()

        self.wait.until(
            EC.element_to_be_clickable(self.STATUSES_LINK)
        ).click()

        self.wait.until(
            EC.presence_of_element_located(self.TABLE)
        )

        self.wait.until(
            lambda driver: not self.is_status_present(name)
        )

    def select_all_statuses(self):
        checkbox = self.wait.until(
            EC.presence_of_element_located(
                self.SELECT_ALL_CHECKBOX
            )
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

    def select_statuses_by_names(self, names):
        for name in names:
            row = self.get_status_row(name)

            checkbox_button = row.find_element(
                By.CSS_SELECTOR,
                "span[aria-label='Select this row']"
            )

            checkbox = checkbox_button.find_element(
                By.CSS_SELECTOR,
                "input[type='checkbox']"
            )

            if not checkbox.is_selected():
                checkbox_button.click()

            self.wait.until(
                lambda driver: checkbox.is_selected()
            )

        self.wait.until(
            EC.element_to_be_clickable(self.BULK_DELETE_BUTTON)
        )

    def delete_selected_statuses(self, names):
        delete_button = self.wait.until(
            EC.element_to_be_clickable(self.BULK_DELETE_BUTTON)
        )

        self.driver.execute_script(
            "arguments[0].scrollIntoView({block: 'center'});",
            delete_button
        )

        self.wait.until(
            EC.element_to_be_clickable(self.BULK_DELETE_BUTTON)
        ).click()

        for name in names:
            self.wait.until(
                lambda driver: not self.is_status_present(name)
            )
