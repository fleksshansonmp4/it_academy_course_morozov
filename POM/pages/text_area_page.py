from playwright.sync_api import Page
from pages.base_page import BasePage

class TextAreaPage(BasePage):

    URL = "https://www.qa-practice.com/elements/textarea/single"

    def __init__(self, page: Page):
        super().__init__(page)
        self.text_area = page.locator("#id_text_area")
        self.submit_button = page.locator("#submit-id-submit")
        self.text_result = page.locator("#result-text")

    def fill_text_area(self, text: str):
        self.text_area.fill(text)

    def submit_click(self):
        self.submit_button.click()