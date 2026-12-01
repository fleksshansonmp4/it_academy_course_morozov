from playwright.sync_api import Page, Dialog
from pages.base_page import BasePage

class AlertPage(BasePage):
    URL = "https://www.qa-practice.com/elements/alert/confirm"

    def __init__(self, page: Page):
        super().__init__(page)
        self.button = page.locator(".a-button")
        self.result = page.locator("#result-text")

    def button_click(self):
        self.button.click()

    def alert_confirm_ok(self):
        self.page.on("dialog", lambda dialog: dialog.accept())