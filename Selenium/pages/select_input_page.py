from selenium.webdriver.common.by import By
from pages.base_page import BasePage
from selenium.webdriver.support.ui import Select

class SelectInputText(BasePage):
    PAGE_URL = "/elements/select/single_select"

    SELECT = (By.ID, 'id_choose_language')
    SUBMIT_BUTTON = (By.ID, 'submit-id-submit')
    RESULT_TEXT = (By.ID, 'result-text')

    def text_input(self, text: str):
        input_field = Select(self.find(self.SELECT))
        input_field.select_by_visible_text(text)

    def press_click_btn(self):
        self.click(self.SUBMIT_BUTTON)

    def return_text(self):
        return self.find(self.RESULT_TEXT).text