from playwright.sync_api import Page
from pages.base_page import BasePage

class IFramePage(BasePage):
    URL = "https://www.qa-practice.com/elements/iframe/iframe_page"

    def __init__(self, page: Page):
        super().__init__(page)
        self.iframe = page.locator("iframe")
        self.submit_button = page.locator("#submit-id-submit")
        self.result_text = page.locator("#result-text")

    def get_frame(self):
        return self.page.frame_locator("iframe")