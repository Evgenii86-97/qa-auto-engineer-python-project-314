from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.action_chains import ActionChains

class TasksPage:
    CREATE_LINK = (By.CSS_SELECTOR, "a[href='#/tasks/create']")
    TITLE_INPUT = (By.NAME, "title")
    CONTENT_INPUT = (By.NAME, "content")
    COMBOBOXES = (By.CSS_SELECTOR, "[role='combobox']")
    SAVE_BUTTON = (By.CSS_SELECTOR, "button[aria-label='Save']")
    CARDS = (By.CSS_SELECTOR, ".MuiCard-root")
    COLUMNS = (By.CSS_SELECTOR, "[data-rfd-droppable-id]")

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)

    def open(self, base_url):
        self.driver.get(base_url.rstrip("/") + "/#/tasks")
        self.wait.until(
            EC.presence_of_element_located(self.CARDS)
        )

    def open_create(self, base_url):
        self.driver.get(base_url.rstrip("/") + "/#/tasks/create")
        self.wait.until(
            EC.visibility_of_element_located(self.TITLE_INPUT)
        )

    def select_dropdown_option(self, index, option_text):
        dropdowns = self.wait.until(
            EC.presence_of_all_elements_located(self.COMBOBOXES)
        )
        dropdown = dropdowns[index]

        self.driver.execute_script(
            "arguments[0].scrollIntoView({block: 'center'});", dropdown
        )
        ActionChains(self.driver).move_to_element(dropdown).click().perform()

        option = self.wait.until(
            EC.element_to_be_clickable((
                By.XPATH,
                f"//*[@role='option' and normalize-space()='{option_text}']"
            ))
        )
        option.click()

        ActionChains(self.driver).send_keys(Keys.ESCAPE).perform()

        self.wait.until(
            lambda driver: not any(
                option.is_displayed()
                for option in driver.find_elements(
                    By.CSS_SELECTOR, "[role='option']"
                )
            )
        )

    def fill_form(self, assignee, title, status, content="", label=None):
        self.select_dropdown_option(0, assignee)

        title_input = self.wait.until(
            EC.visibility_of_element_located(self.TITLE_INPUT)
        )
        title_input.click()
        title_input.send_keys(Keys.CONTROL, "a")
        title_input.send_keys(Keys.BACKSPACE)
        title_input.send_keys(title)

        content_input = self.driver.find_element(*self.CONTENT_INPUT)
        content_input.click()
        content_input.send_keys(Keys.CONTROL, "a")
        content_input.send_keys(Keys.BACKSPACE)
        content_input.send_keys(content)

        self.select_dropdown_option(1, status)

        if label:
            self.select_dropdown_option(2, label)

    def save(self):
        self.wait.until(
            EC.element_to_be_clickable(self.SAVE_BUTTON)
        ).click()

    def get_card(self, title):
        return self.wait.until(
            EC.presence_of_element_located((
                By.XPATH,
                f"//div[contains(@class,'MuiCard-root')][.//*[normalize-space()='{title}']]"
            ))
        )

    def open_edit(self, title):
        card = self.get_card(title)
        card.find_element(By.CSS_SELECTOR, "a[aria-label='Edit']").click()

    def delete(self):
        self.wait.until(
            EC.element_to_be_clickable((
                By.CSS_SELECTOR, "button[aria-label='Delete']"
            ))
        ).click()

    def get_card_count(self):
        return len(self.driver.find_elements(*self.CARDS))

    def is_card_present(self, title):
        return any(
            card.is_displayed()
            for card in self.driver.find_elements(
                By.XPATH,
                f"//div[contains(@class,'MuiCard-root')][.//*[normalize-space()='{title}']]"
            )
        )

    def get_card_in_column(self, column_id, title):
        return self.wait.until(
            EC.visibility_of_element_located((
                By.XPATH,
                f"//*[@data-rfd-droppable-id='{column_id}']"
                f"//div[contains(@class,'MuiCard-root')]"
                f"[.//*[normalize-space()='{title}']]"
            ))
        )

    def get_card_description(self, title):
        card = self.get_card(title)
        return card.find_element(
            By.CSS_SELECTOR, ".MuiTypography-body2"
        ).text
