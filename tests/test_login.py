"""Login: the entry point every other journey depends on."""
import pytest
from selenium.webdriver.common.by import By

from pages.login_page import LoginPage

EXPECTED_LOCATIONS = ["Emergency", "General Ward", "OPD-1", "OPD-2", "Pediatric Ward", "Registration Desk"]


@pytest.mark.live
def test_login_page_renders_both_fields(driver, base_url):
    page = LoginPage(driver).load(base_url)
    assert driver.find_elements(By.CSS_SELECTOR, "input[name='username']"), "username field missing"
    assert driver.find_elements(By.CSS_SELECTOR, "input[type='password']"), "password field missing"
    assert page.find(*page.LOGIN_BUTTON).is_displayed()


@pytest.mark.live
def test_wrong_password_does_not_reach_the_location_step(driver, base_url):
    page = LoginPage(driver).load(base_url)
    page.submit_credentials("superman", "definitely-not-the-password")
    page.settle(6)
    assert "loginLocation" not in driver.current_url
    assert "/dashboard" not in driver.current_url


@pytest.mark.live
def test_location_list_offers_every_configured_location(driver, base_url):
    page = LoginPage(driver).load(base_url)
    page.submit_credentials("superman", "Admin123")
    page.wait_for_url_contains("loginLocation")
    options = page.location_options()
    for location in EXPECTED_LOCATIONS:
        assert location in options, f"{location} missing from {options}"


@pytest.mark.live
def test_valid_login_reaches_the_dashboard(logged_in_driver):
    assert "/dashboard" in logged_in_driver.current_url


@pytest.mark.live
def test_admin_account_cannot_complete_login(driver, base_url):
    """HM-01: the demo's admin user authenticates but has no provider record,
    so the app refuses it with 'Could not get provider for the current user.'"""
    page = LoginPage(driver).load(base_url)
    page.submit_credentials("admin", "Admin123")
    page.settle(8)
    assert "/dashboard" not in driver.current_url, "admin reached the dashboard"
    assert page.has_text("Could not get provider for the current user", timeout=20), (
        "expected the provider error, page said: " + page.body_text()[:200]
    )
