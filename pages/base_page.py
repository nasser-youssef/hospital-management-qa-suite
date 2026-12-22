"""Shared behaviour for every page object: waiting, safe clicks, text reads."""
import time

from selenium.common.exceptions import TimeoutException
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait


class BasePage:
    TIMEOUT = 25

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, self.TIMEOUT)

    def open(self, url):
        self.driver.get(url)
        return self

    def find(self, by, value):
        return self.wait.until(EC.presence_of_element_located((by, value)))

    def find_all(self, by, value):
        return self.driver.find_elements(by, value)

    def click(self, by, value):
        element = self.wait.until(EC.element_to_be_clickable((by, value)))
        element.click()
        return element

    def type_into(self, by, value, text):
        element = self.find(by, value)
        element.clear()
        element.send_keys(text)
        return element

    def text_of(self, by, value):
        return self.find(by, value).text

    def body_text(self):
        return self.driver.find_element(By.TAG_NAME, "body").text

    def has_text(self, text, timeout=15):
        try:
            WebDriverWait(self.driver, timeout).until(
                lambda d: text.lower() in d.find_element(By.TAG_NAME, "body").text.lower()
            )
            return True
        except TimeoutException:
            return False

    def wait_for_url_contains(self, fragment, timeout=None):
        return WebDriverWait(self.driver, timeout or self.TIMEOUT).until(
            EC.url_contains(fragment)
        )

    @staticmethod
    def settle(seconds=1.0):
        time.sleep(seconds)
