"""Registration: patient search and the create-patient form."""
import pytest
from selenium.webdriver.common.by import By

from pages.registration_page import RegistrationPage


@pytest.mark.live
def test_search_tab_exposes_the_three_lookup_fields(logged_in_driver, base_url):
    page = RegistrationPage(logged_in_driver).load(base_url)
    assert page.find(*page.ID_FIELD).is_displayed()
    assert page.find(*page.NAME_FIELD).is_displayed()
    assert page.find(*page.PHONE_FIELD).is_displayed()


@pytest.mark.live
def test_unknown_identifier_returns_no_patient_rows(logged_in_driver, base_url):
    page = RegistrationPage(logged_in_driver).load(base_url)
    page.search_by_identifier("QA-NOT-A-REAL-ID-0001")
    assert page.result_rows() == []


@pytest.mark.live
def test_create_new_control_is_present_and_enabled(logged_in_driver, base_url):
    """HM-02: on this demo the create-patient route falls back to search, so the
    suite asserts the control exists and is enabled rather than that the form opens."""
    page = RegistrationPage(logged_in_driver).load(base_url)
    controls = [
        element for element in page.find_all(By.XPATH, "//*[normalize-space(.)='Create New']")
        if element.is_displayed()
    ]
    assert controls, "Create New control is not shown on the search tab"
    assert controls[0].is_enabled()


@pytest.mark.live
def test_create_patient_route_falls_back_to_search(logged_in_driver, base_url):
    """Documents the demo limitation behind HM-02: /#/create redirects to /#/search."""
    page = RegistrationPage(logged_in_driver).load(base_url)
    page.open_create_tab()
    assert page.driver.current_url.endswith("#/search")
