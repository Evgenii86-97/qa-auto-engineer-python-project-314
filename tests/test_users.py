import os

from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC

from pages.users_page import UsersPage

def test_users_list(authenticated_driver):
    users_page = UsersPage(authenticated_driver)
    users_page.open(os.environ["APP_BASE_URL"])

    assert len(users_page.get_users()) == 8

    headers = users_page.get_table_headers()

    assert "Email" in headers
    assert "First name" in headers
    assert "Last name" in headers

    user = users_page.get_user_data("john@google.com")

    assert user["email"] == "john@google.com"
    assert user["first_name"] == "John"
    assert user["last_name"] == "Doe"

def test_create_user(authenticated_driver):
    users_page = UsersPage(authenticated_driver)
    users_page.open(os.environ["APP_BASE_URL"])

    email = "qa.new.user@example.com"

    users_page.create_user(email, "QA", "NewUser")

    assert users_page.is_user_present(email)

def test_edit_user(authenticated_driver):
    users_page = UsersPage(authenticated_driver)
    users_page.open(os.environ["APP_BASE_URL"])
    users_page.open_user("john@google.com")

    assert authenticated_driver.find_element(
        By.NAME, "email"
    ).get_attribute("value") == "john@google.com"

    assert authenticated_driver.find_element(
        By.NAME, "firstName"
    ).get_attribute("value") == "John"

    assert authenticated_driver.find_element(
        By.NAME, "lastName"
    ).get_attribute("value") == "Doe"

    users_page.fill_form(
        "john@google.com",
        "JohnEdited",
        "DoeEdited"
    )

    assert authenticated_driver.find_element(
        By.NAME, "email"
    ).get_attribute("value") == "john@google.com"

    assert authenticated_driver.find_element(
        By.NAME, "firstName"
    ).get_attribute("value") == "JohnEdited"

    assert authenticated_driver.find_element(
        By.NAME, "lastName"
    ).get_attribute("value") == "DoeEdited"

    users_page.save()

    notification = users_page.wait.until(
        EC.visibility_of_element_located(
            (By.CSS_SELECTOR, ".MuiSnackbarContent-message")
        )
    )

    assert "updated" in notification.text.lower()

    users_page.wait.until(
        EC.element_to_be_clickable(users_page.USERS_LINK)
    ).click()

    users_page.wait.until(
        EC.presence_of_element_located(users_page.TABLE)
    )

    user = users_page.get_user_data("john@google.com")

    assert user["first_name"] == "JohnEdited"
    assert user["last_name"] == "DoeEdited"

def test_create_user_invalid_email(authenticated_driver):
    users_page = UsersPage(authenticated_driver)
    users_page.open(os.environ["APP_BASE_URL"])
    users_page.open_create_form()

    users_page.fill_form("invalid-email", "QA", "Tester")
    users_page.save()

    users_page.wait.until(
        lambda d: d.find_element(
            By.NAME, "email"
        ).get_attribute("aria-invalid") == "true"
    )

    assert users_page.is_email_invalid()

def test_edit_user_invalid_email(authenticated_driver):
    users_page = UsersPage(authenticated_driver)
    users_page.open(os.environ["APP_BASE_URL"])
    users_page.open_user("john@google.com")

    users_page.fill_form("invalid-email", "John", "Doe")
    users_page.save()

    users_page.wait.until(
        lambda d: d.find_element(
            By.NAME, "email"
        ).get_attribute("aria-invalid") == "true"
    )

    assert users_page.is_email_invalid()

def test_delete_user(authenticated_driver):
    users_page = UsersPage(authenticated_driver)
    users_page.open(os.environ["APP_BASE_URL"])

    email = "qa.delete.user@example.com"

    users_page.create_user(email, "QA", "DeleteMe")

    assert users_page.is_user_present(email)

    users_page.open_user(email)
    users_page.delete_user(email)

    assert not users_page.is_user_present(email)

def test_bulk_delete_users(authenticated_driver):
    users_page = UsersPage(authenticated_driver)
    users_page.open(os.environ["APP_BASE_URL"])

    initial_count = len(users_page.get_users())
    assert initial_count == 8

    users_page.select_all_users()

    users_page.delete_selected_users()

    assert len(users_page.get_users()) == 0
