import os
from uuid import uuid4

from pages.statuses_page import StatusesPage

def open_statuses(driver):
    statuses_page = StatusesPage(driver)
    statuses_page.open(os.environ["APP_BASE_URL"])
    return statuses_page

def test_statuses_list(authenticated_driver):
    statuses_page = open_statuses(authenticated_driver)

    assert len(statuses_page.get_statuses()) >= 5

def test_create_status(authenticated_driver):
    statuses_page = open_statuses(authenticated_driver)

    unique_id = uuid4().hex[:8]
    name = f"Test status {unique_id}"
    slug = f"test_status_{unique_id}"

    statuses_page.create_status(name, slug)

    assert statuses_page.is_status_present(name)
    assert statuses_page.get_status_data(name)["slug"] == slug

def test_edit_status(authenticated_driver):
    statuses_page = open_statuses(authenticated_driver)

    unique_id = uuid4().hex[:8]
    old_name = f"Old status {unique_id}"
    new_name = f"New status {unique_id}"
    new_slug = f"new_status_{unique_id}"

    statuses_page.create_status(old_name, f"old_status_{unique_id}")
    statuses_page.edit_status(old_name, new_name, new_slug)

    assert not statuses_page.is_status_present(old_name)
    assert statuses_page.is_status_present(new_name)
    assert statuses_page.get_status_data(new_name)["slug"] == new_slug

def test_delete_status(authenticated_driver):
    statuses_page = open_statuses(authenticated_driver)

    unique_id = uuid4().hex[:8]
    name = f"Delete status {unique_id}"
    slug = f"delete_status_{unique_id}"

    statuses_page.create_status(name, slug)
    statuses_page.delete_status(name)

    assert not statuses_page.is_status_present(name)

def test_bulk_delete_statuses(authenticated_driver):
    statuses_page = open_statuses(authenticated_driver)

    unique_id = uuid4().hex[:8]

    first_name = f"Bulk status 1 {unique_id}"
    first_slug = f"bulk_status_1_{unique_id}"

    second_name = f"Bulk status 2 {unique_id}"
    second_slug = f"bulk_status_2_{unique_id}"

    statuses_page.create_status(first_name, first_slug)
    statuses_page.create_status(second_name, second_slug)

    statuses_page.select_statuses_by_names(
        [first_name, second_name]
    )

    statuses_page.delete_selected_statuses(
        [first_name, second_name]
    )

    assert not statuses_page.is_status_present(first_name)
    assert not statuses_page.is_status_present(second_name)
