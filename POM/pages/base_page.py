from playwright.sync_api import Page

class BasePage:
    URL = None

    def __init__(self, page: Page):
        self.page = page

    def open(self):
        if self.URL is None:
            raise ValueError(f"Укажите атрибут URL в классе {self.__class__.__name__}")
        self.page.goto(self.URL)
