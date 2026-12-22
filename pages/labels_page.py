from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

class LabelsPage:
    NAME_INPUT = (By.NAME, "name")

    SAVE_BUTTON = (By.CSS_SELECTOR, "button[aria-label='Save']")
    DELETE_BUTTON = (By.CSS_SELECTOR, "button[aria-label='Delete']")

    TABLE = (By.CSS_SELECTOR, "table.MuiTable-root")
    TABLE_ROWS = (By.CSS_SELECTOR, "tbody tr")

    BULK_DELETE_BUTTON = (
        By.CSS_SELECTOR,
        "button[aria-label='Delete']"
    )

    CREATE_LINK = (
        By.CSS_SELECTOR,
        "a[href='#/labels/create']"
    )
    LABELS_LINK = (
        By.CSS_SELECTOR,
        "a[href='#/labels']"
    )

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 15)

    def open(self, base_url):
        self.driver.get(
            base_url.rstrip("/") + "/#/labels"
        )
        self.wait.until(
            EC.presence_of_element_located(self.TABLE)
        )

    def get_labels(self):
        return self.driver.find_elements(*self.TABLE_ROWS)

    def get_label_row(self, name):
        return self.wait.until(
            EC.presence_of_element_located(
                (
                    By.XPATH,
                    "//tbody/tr[.//td[contains(@class, 'column-name') "
                    f"and normalize-space()='{name}']]"
                )
            )
        )

    def is_label_present(self, name):
        return len(
            self.driver.find_elements(
                By.XPATH,
                "//tbody/tr[.//td[contains(@class, 'column-name') "
                f"and normalize-space()='{name}']]"
            )
        ) > 0

    def get_label_data(self, name):
        row = self.get_label_row(name)

        return {
            "name": row.find_element(
                By.CSS_SELECTOR, "td.column-name"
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

    def fill_form(self, name):
        field = self.wait.until(
            EC.visibility_of_element_located(self.NAME_INPUT)
        )
        field.click()
        field.send_keys(Keys.CONTROL, "a")
        field.send_keys(Keys.BACKSPACE)
        field.send_keys(name)

    def save(self):
        self.wait.until(
            EC.element_to_be_clickable(self.SAVE_BUTTON)
        ).click()

    def create_label(self, name):
        self.open_create_form()
        self.fill_form(name)
        self.save()

        self.wait.until(
            EC.element_to_be_clickable(self.LABELS_LINK)
        ).click()

        self.wait.until(
            EC.presence_of_element_located(self.TABLE)
        )

        self.get_label_row(name)

    def open_label(self, name):
        row = self.get_label_row(name)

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

    def edit_label(self, old_name, new_name):
        self.open_label(old_name)
        self.fill_form(new_name)
        self.save()

        self.wait.until(
            EC.element_to_be_clickable(self.LABELS_LINK)
        ).click()

        self.wait.until(
            EC.presence_of_element_located(self.TABLE)
        )

        self.get_label_row(new_name)

    def delete_label(self, name):
        self.open_label(name)

        self.wait.until(
            EC.element_to_be_clickable(self.DELETE_BUTTON)
        ).click()

        self.wait.until(
            EC.element_to_be_clickable(self.LABELS_LINK)
        ).click()

        self.wait.until(
            EC.presence_of_element_located(self.TABLE)
        )

        self.wait.until(
            lambda driver: not self.is_label_present(name)
        )

    def select_labels_by_names(self, names):
        for name in names:
            row = self.get_label_row(name)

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

    def delete_selected_labels(self, names):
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
                lambda driver: not self.is_label_present(name)
            )
