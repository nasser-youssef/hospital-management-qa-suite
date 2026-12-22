"""Patient registration module: the search tab and the create-patient form."""
from selenium.webdriver.common.by import By

from .base_page import BasePage


class RegistrationPage(BasePage):
    SEARCH_TAB = (By.XPATH, "//a[normalize-space(.)='Search'] | //*[normalize-space(.)='Search'][@ng-click]")
    CREATE_TAB = (By.XPATH, "//a[normalize-space(.)='Create New'] | //*[normalize-space(.)='Create New']")
    ID_FIELD = (By.CSS_SELECTOR, "input#registrationNumber")
    NAME_FIELD = (By.CSS_SELECTOR, "input#name")
    PHONE_FIELD = (By.CSS_SELECTOR, "input#customAttribute")
    SEARCH_BUTTON = (By.XPATH, "//button[normalize-space(.)='Search']")
    RESULT_ROWS = (By.CSS_SELECTOR, "table tbody tr")

    def load(self, base_url):
        self.open(base_url.rstrip("/") + "/bahmni/registration/index.html#/search")
        self.find(*self.ID_FIELD)
        return self

    def search_by_identifier(self, identifier):
        self.type_into(*self.ID_FIELD, text=identifier)
        buttons = self.find_all(*self.SEARCH_BUTTON)
        buttons[-1].click()
        self.settle(3)
        return self

    def result_rows(self):
        return [row for row in self.find_all(*self.RESULT_ROWS) if row.text.strip()]

    def open_create_tab(self):
        """Registration exposes the form on its own route, so go there directly."""
        base = self.driver.current_url.split("/bahmni/registration")[0]
        self.open(base + "/bahmni/registration/index.html#/create")
        self.settle(5)
        return self

    def visible_field_labels(self):
        return [label.text.strip() for label in self.find_all(By.CSS_SELECTOR, "label") if label.text.strip()]
