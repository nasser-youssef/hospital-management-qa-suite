"""Shared fixtures. The suite runs against the public Bahmni demo by default."""
import os
import time

import pytest
from selenium import webdriver
from selenium.webdriver.chrome.options import Options

from pages.dashboard_page import DashboardPage
from pages.login_page import LoginPage

BASE_URL = os.getenv("BAHMNI_URL", "https://demo.mybahmni.org")
USERNAME = os.getenv("BAHMNI_USER", "superman")
PASSWORD = os.getenv("BAHMNI_PASS", "Admin123")
LOCATION = os.getenv("BAHMNI_LOCATION", "OPD-1")


def build_driver():
    options = Options()
    options.add_argument("--headless=new")
    options.add_argument("--no-sandbox")
    options.add_argument("--disable-dev-shm-usage")
    options.add_argument("--window-size=1400,1100")
    return webdriver.Chrome(options=options)


@pytest.fixture(scope="session")
def base_url():
    return BASE_URL


@pytest.fixture()
def driver():
    """A fresh browser per test: the demo is sticky about repeated logins."""
    driver = build_driver()
    yield driver
    driver.quit()


@pytest.fixture(scope="session")
def session_driver():
    driver = build_driver()
    yield driver
    driver.quit()


def do_login(driver, attempts=3):
    """Log in and land on the dashboard. The public demo occasionally answers a
    repeated login with a stale session, so a stale one is dropped and retried."""
    last = ""
    for _ in range(attempts):
        page = LoginPage(driver).load(BASE_URL)
        page.submit_credentials(USERNAME, PASSWORD)
        page.settle(5)
        last = driver.current_url
        if "dashboard" in last:
            return page
        if "loginLocation" in last:
            try:
                page.choose_location(LOCATION)
                page.continue_to_dashboard()
                return page
            except Exception:
                last = driver.current_url
        driver.delete_all_cookies()
    raise AssertionError(f"could not reach the dashboard, last url: {last}")


@pytest.fixture(scope="session")
def logged_in_driver(session_driver):
    """One browser, logged in once, shared by the journey tests."""
    do_login(session_driver)
    time.sleep(1)
    return session_driver


@pytest.fixture()
def dashboard(logged_in_driver, base_url):
    page = DashboardPage(logged_in_driver)
    page.open(base_url.rstrip("/") + "/bahmni/home/index.html#/dashboard")
    page.settle(4)
    return page
