import os
from uuid import uuid4

from pages.labels_page import LabelsPage

def open_labels(driver):
    labels_page = LabelsPage(driver)
    labels_page.open(os.environ["APP_BASE_URL"])
    return labels_page

def test_labels_list(authenticated_driver):
    labels_page = open_labels(authenticated_driver)

    assert len(labels_page.get_labels()) >= 5

def test_create_label(authenticated_driver):
    labels_page = open_labels(authenticated_driver)

    name = f"Test label {uuid4().hex[:8]}"

    labels_page.create_label(name)

    assert labels_page.is_label_present(name)
    assert labels_page.get_label_data(name)["name"] == name

def test_edit_label(authenticated_driver):
    labels_page = open_labels(authenticated_driver)

    unique_id = uuid4().hex[:8]
    old_name = f"Old label {unique_id}"
    new_name = f"New label {unique_id}"

    labels_page.create_label(old_name)
    labels_page.edit_label(old_name, new_name)

    assert not labels_page.is_label_present(old_name)
    assert labels_page.is_label_present(new_name)

def test_delete_label(authenticated_driver):
    labels_page = open_labels(authenticated_driver)

    name = f"Delete label {uuid4().hex[:8]}"

    labels_page.create_label(name)
    labels_page.delete_label(name)

    assert not labels_page.is_label_present(name)

def test_bulk_delete_labels(authenticated_driver):
    labels_page = open_labels(authenticated_driver)

    unique_id = uuid4().hex[:8]

    first_name = f"Bulk label 1 {unique_id}"
    second_name = f"Bulk label 2 {unique_id}"

    labels_page.create_label(first_name)
    labels_page.create_label(second_name)

    labels_page.select_labels_by_names(
        [first_name, second_name]
    )

    labels_page.delete_selected_labels(
        [first_name, second_name]
    )

    assert not labels_page.is_label_present(first_name)
    assert not labels_page.is_label_present(second_name)
