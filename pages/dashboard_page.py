"""The Bahmni home dashboard: the module tiles a user lands on after login."""
from selenium.webdriver.common.by import By

from .base_page import BasePage


class DashboardPage(BasePage):
    MODULE_LINK = (By.CSS_SELECTOR, "a.button.app.big")

    def module_names(self):
        return [a.text.strip() for a in self.find_all(*self.MODULE_LINK) if a.text.strip()]

    def module_hrefs(self):
        return {a.text.strip(): a.get_attribute("href") for a in self.find_all(*self.MODULE_LINK)}

    def open_module(self, name):
        href = self.module_hrefs()[name]
        self.open(href)
        return href
