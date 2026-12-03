from selenium.webdriver.common.by import By
from pages.base_page import BasePage

class TextAreaPage(BasePage):
    PAGE_URL = "/elements/textarea/single"

    TEXT_AREA = (By.ID, 'id_text_area')
    SUBMIT_BUTTON = (By.ID, 'submit-id-submit')
    RESULT_TEXT = (By.ID, 'result-text')

    def press_click_btn(self):
        self.click(self.SUBMIT_BUTTON)

    def text_area_input(self, text: str):
        input_field = self.find(self.TEXT_AREA)
        input_field.send_keys(text)

    def return_text(self):
        return self.find(self.RESULT_TEXT).text