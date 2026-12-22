"""Bahmni login: credentials, then the mandatory login-location step."""
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import Select

from .base_page import BasePage


class LoginPage(BasePage):
    USERNAME = (By.CSS_SELECTOR, "input[name='username']")
    PASSWORD = (By.CSS_SELECTOR, "input[type='password']")
    LOGIN_BUTTON = (By.XPATH, "//button[contains(.,'Login')]")
    LOCATION_SELECT = (By.TAG_NAME, "select")
    CONTINUE = (By.XPATH, "//button[contains(.,'Continue')]")

    def load(self, base_url):
        url = base_url.rstrip("/") + "/bahmni/home/index.html#/login"
        self.open(url)
        # a session left over from an earlier test skips the login screen, so drop it
        if "/login" not in self.driver.current_url or not self.driver.find_elements(*self.USERNAME):
            self.driver.delete_all_cookies()
            self.open(url)
        self.find(*self.USERNAME)
        return self

    def submit_credentials(self, username, password):
        self.type_into(*self.USERNAME, text=username)
        self.driver.find_elements(*self.PASSWORD)[0].send_keys(password)
        self.click(*self.LOGIN_BUTTON)
        return self

    def location_options(self):
        select = self.find(*self.LOCATION_SELECT)
        return [option.text.strip() for option in select.find_elements(By.TAG_NAME, "option")]

    def choose_location(self, location):
        select = Select(self.find(*self.LOCATION_SELECT))
        select.select_by_visible_text(location)
        return self

    def continue_to_dashboard(self):
        # the Continue button is inside an Angular view; a JS click is reliable here
        button = self.find(*self.CONTINUE)
        self.driver.execute_script("arguments[0].click()", button)
        self.wait_for_url_contains("/dashboard")
        return self
