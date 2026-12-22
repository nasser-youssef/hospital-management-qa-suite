"""Administration module: the support tools listed on its dashboard."""
from selenium.webdriver.common.by import By

from .base_page import BasePage


class AdminPage(BasePage):
    def load(self, base_url):
        self.open(base_url.rstrip("/") + "/bahmni/admin/#/dashboard")
        self.settle(6)
        return self

    def tools(self):
        text = self.body_text()
        known = ["CSV Upload", "CSV Export", "Audit Log", "Order Set", "Beds"]
        return [tool for tool in known if tool.lower() in text.lower()]
