from playwright.sync_api import Page
from pages.base_page import BasePage

class PopUpPage(BasePage):
    URL = "https://www.qa-practice.com/elements/popup/modal"

    def __init__(self, page: Page):
        super().__init__(page)
        self.launch_button = page.locator(".btn-primary")
        self.text_result = page.locator(".result-text")

    def launch_pop_up(self):
        self.page.get_by_role("button", name="Launch Pop-Up").click()

    def checkbox_pop_up_modal(self):
        modal = self.page.get_by_role("dialog")
        modal.locator("#id_checkbox_0").check()
        modal.locator("[type='submit']").click()

    def close_pop_up_modal(self):
        modal = self.page.get_by_role("dialog")
        modal.locator("#id_checkbox_0").check()
        modal.locator(".btn-secondary").click()