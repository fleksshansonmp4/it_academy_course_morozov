from playwright.sync_api import Page
from pages.base_page import BasePage

class SelectPage(BasePage):
    URL = "https://www.qa-practice.com/elements/select/single_select"

    def __init__(self, page: Page):
        super().__init__(page)
        self.select_lang = page.locator(".form-select")
        self.submit_button = page.locator("#submit-id-submit")
        self.text_result = page.locator("#result-text")

    def choose_lang(self, lang: str):
        self.select_lang.select_option(lang)

    def submit_click(self):
        self.submit_button.click()