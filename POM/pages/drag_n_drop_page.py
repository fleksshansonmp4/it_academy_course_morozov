from playwright.sync_api import Page
from pages.base_page import BasePage

class DragNDropPage(BasePage):
    URL = "https://www.qa-practice.com/elements/dragndrop/boxes"

    def __init__(self, page: Page):
        super().__init__(page)
        self.source = page.locator("#rect-draggable")
        self.target = page.locator("#rect-droppable")
        self.req_header = page.locator("#req_header")

    def drag_n_drop(self):
        self.source.drag_to(self.target)

    def drag_not_n_drop(self):
        self.source.drag_to(self.req_header)