from selenium.webdriver.common.by import By
from pages.base_page import BasePage

class CheckboxPage(BasePage):
    PAGE_URL = "/elements/checkbox/single_checkbox"

    CHECKBOX = (By.ID, 'id_checkbox_0')
    SUBMIT_BTN = (By.ID, 'submit-id-submit')
    RESULT_TEXT = (By.ID, 'result-text')

    def checkbox_checked(self):
        self.click(self.CHECKBOX)

    def submit_click(self):
        self.click(self.SUBMIT_BTN)

    def result_take_text(self):
        return self.find(self.RESULT_TEXT).text
