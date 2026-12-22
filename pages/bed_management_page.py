"""Bed management module: admission board and the patient lookup box."""
from selenium.webdriver.common.by import By

from .base_page import BasePage


class BedManagementPage(BasePage):
    PATIENT_ID = (By.CSS_SELECTOR, "input#patientIdentifier")

    def load(self, base_url):
        self.open(base_url.rstrip("/") + "/bahmni/bedmanagement/#/home")
        self.settle(6)
        return self

    def has_patient_lookup(self):
        return len(self.find_all(*self.PATIENT_ID)) > 0

    def board_columns(self):
        text = self.body_text()
        known = ["To Admit", "Admitted", "To Discharge"]
        return [column for column in known if column.lower() in text.lower()]
