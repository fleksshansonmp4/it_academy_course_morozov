from selenium.webdriver.common.by import By
from pages.base_page import BasePage

class ButtonPage(BasePage):
    PAGE_URL = "/elements/button/simple"

    CLICK_BTN = (By.ID, 'submit-id-submit')
    RESULT_TEXT = (By.ID, 'result-text')

    def press_click_btn(self):
        self.click(self.CLICK_BTN)

    def return_text(self):
        return self.find(self.RESULT_TEXT).text