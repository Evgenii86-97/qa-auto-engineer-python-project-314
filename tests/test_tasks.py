import os
from uuid import uuid4

from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

from pages.tasks_page import TasksPage
from selenium.webdriver.common.action_chains import ActionChains

ASSIGNEE = "emily@example.com"

def open_tasks(authenticated_driver):
    tasks_page = TasksPage(authenticated_driver)

    tasks_page.open(os.environ["APP_BASE_URL"])

    return tasks_page

def create_test_task(tasks_page, title):
    tasks_page.open_create(os.environ["APP_BASE_URL"])
    tasks_page.fill_form(
        assignee=ASSIGNEE,
        title=title,
        status="Draft",
        content="Test task content",
        label="bug",
    )
    tasks_page.save()
    tasks_page.open(os.environ["APP_BASE_URL"])

def test_tasks_list(authenticated_driver):
    tasks_page = open_tasks(authenticated_driver)

    assert tasks_page.get_card_count() >= 15

def test_create_task(authenticated_driver):
    tasks_page = open_tasks(authenticated_driver)
    title = f"Test task {uuid4().hex[:8]}"

    create_test_task(tasks_page, title)

    card = tasks_page.get_card_in_column("1", title)
    assert card.is_displayed()

def test_edit_task(authenticated_driver):
    tasks_page = open_tasks(authenticated_driver)

    unique_id = uuid4().hex[:8]
    old_title = f"Old task {unique_id}"
    new_title = f"New task {unique_id}"
    new_content = "Edited task content"

    create_test_task(tasks_page, old_title)

    tasks_page.open_edit(old_title)
    tasks_page.fill_form(
        assignee=ASSIGNEE,
        title=new_title,
        status="To Review",
        content=new_content,
    )
    tasks_page.save()

    card = tasks_page.get_card_in_column("2", new_title)
    assert card.is_displayed()
    assert tasks_page.get_card_description(new_title) == new_content

def test_delete_task(authenticated_driver):
    tasks_page = open_tasks(authenticated_driver)
    title = f"Delete task {uuid4().hex[:8]}"

    create_test_task(tasks_page, title)

    tasks_page.open_edit(title)
    tasks_page.delete()

    WebDriverWait(authenticated_driver, 10).until(
        lambda driver: driver.current_url.endswith("/#/tasks")
    )

    tasks_page.get_card("Task 1")

    assert not tasks_page.is_card_present(title)

def test_filter_tasks_by_assignee(authenticated_driver):
    tasks_page = open_tasks(authenticated_driver)
    title = f"Assignee filter {uuid4().hex[:8]}"

    create_test_task(tasks_page, title)

    assert tasks_page.is_card_present(title)
    assert tasks_page.is_card_present("Task 1")

    tasks_page.select_dropdown_option(0, ASSIGNEE)

    WebDriverWait(authenticated_driver, 10).until(
        lambda driver: not tasks_page.is_card_present("Task 1")
    )

    assert tasks_page.is_card_present(title)

def test_filter_tasks_by_status(authenticated_driver):
    tasks_page = open_tasks(authenticated_driver)
    title = f"Status filter {uuid4().hex[:8]}"

    create_test_task(tasks_page, title)

    assert tasks_page.is_card_present(title)
    assert tasks_page.is_card_present("Task 1")

    tasks_page.select_dropdown_option(1, "Draft")

    WebDriverWait(authenticated_driver, 10).until(
        lambda driver: not tasks_page.is_card_present("Task 1")
    )

    assert tasks_page.is_card_present(title)

def test_filter_tasks_by_label(authenticated_driver):
    tasks_page = open_tasks(authenticated_driver)
    title = f"Label filter {uuid4().hex[:8]}"

    create_test_task(tasks_page, title)

    assert tasks_page.is_card_present(title)
    assert tasks_page.is_card_present("Task 1")

    tasks_page.select_dropdown_option(2, "bug")

    WebDriverWait(authenticated_driver, 10).until(
        lambda driver: not tasks_page.is_card_present("Task 1")
    )

    assert tasks_page.is_card_present(title)

def test_move_task_between_columns(authenticated_driver):
    open_tasks(authenticated_driver)

    source = authenticated_driver.find_element(
        By.CSS_SELECTOR, "[data-rfd-droppable-id='1']"
    )
    target = authenticated_driver.find_element(
        By.CSS_SELECTOR, "[data-rfd-droppable-id='2']"
    )

    card = source.find_element(
        By.CSS_SELECTOR, "[data-rfd-draggable-id]"
    )
    task_id = card.get_attribute("data-rfd-draggable-id")

    handle = card

    authenticated_driver.execute_script(
        "arguments[0].scrollIntoView({block: 'center'});", handle
    )

    ActionChains(authenticated_driver) \
        .move_to_element(handle) \
        .click_and_hold() \
        .pause(0.3) \
        .move_by_offset(0, 20) \
        .pause(0.3) \
        .move_to_element(target) \
        .pause(1) \
        .release() \
        .perform()

    WebDriverWait(authenticated_driver, 10).until(
        lambda d: d.find_elements(
            By.CSS_SELECTOR,
            f"[data-rfd-droppable-id='2'] "
            f"[data-rfd-draggable-id='{task_id}']"
        )
    )
