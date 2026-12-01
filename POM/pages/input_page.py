from playwright.sync_api import Page
from pages.base_page import BasePage

class InputPage(BasePage):
    URL = "https://www.qa-practice.com/elements/input/simple"

    def __init__(self, page: Page):
        super().__init__(page)
        self.text_string = page.locator("#id_text_string")
        self.result = page.locator("#result-text")


    def fill_string(self, text:str):
        self.text_string.fill(text)

    def press_button(self, button:str):
        self.text_string.press(button)

