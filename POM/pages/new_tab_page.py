from playwright.sync_api import Page
from pages.base_page import BasePage

class NewTabPage(BasePage):
    URL = "https://www.qa-practice.com/elements/new_tab/link"

    def __init__(self, page: Page):
        super().__init__(page)
        self.new_page_link = page.locator("#new-page-link")


    def click_link(self):
        with self.page.context.expect_page() as new_page_info:
            self.new_page_link.click()
        new_page = new_page_info.value
        new_page.wait_for_load_state()
        return new_page

    def hover_link(self):
        self.new_page_link.click()