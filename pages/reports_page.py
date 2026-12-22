"""Reports module: the list of report definitions and their run controls."""
from selenium.webdriver.common.by import By

from .base_page import BasePage


class ReportsPage(BasePage):
    RUN_BUTTONS = (By.XPATH, "//button[normalize-space(.)='Run Now']")
    FORMAT_SELECTS = (By.CSS_SELECTOR, "select")

    def load(self, base_url):
        self.open(base_url.rstrip("/") + "/bahmni/reports/#/dashboard/reports")
        self.settle(6)
        return self

    def run_button_count(self):
        return len(self.find_all(*self.RUN_BUTTONS))

    def format_options(self):
        options = set()
        for select in self.find_all(*self.FORMAT_SELECTS):
            for option in select.find_elements(By.TAG_NAME, "option"):
                if option.text.strip():
                    options.add(option.text.strip())
        return options
