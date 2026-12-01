from playwright.sync_api import Page
from pages.base_page import BasePage

class ButtonDisabledPage(BasePage):
    URL = "https://www.qa-practice.com/elements/button/disabled"

    def __init__(self, page: Page):
        super().__init__(page)
        self.button_submit = page.locator("#submit-id-submit")
        self.result_text = page.locator("#result-text")
        self.select_state = page.locator("#id_select_state")

    def click_button_submit(self):
        self.button_submit.click()

    def select_button_state(self, state: str):
        self.select_state.select_option(state)