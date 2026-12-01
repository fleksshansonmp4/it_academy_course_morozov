from playwright.sync_api import Page
from pages.base_page import BasePage

class CheckBoxPage(BasePage):
    URL = "https://www.qa-practice.com/elements/checkbox/single_checkbox"

    def __init__(self, page: Page):
        super().__init__(page)
        self.checkbox = page.locator("#id_checkbox_0")
        self.submit_button = page.locator("#submit-id-submit")
        self.result_text = page.locator("#result-text")

    def checkbox_state_check(self):
        self.checkbox.check()

    def submit_button_click(self):
        self.submit_button.click()