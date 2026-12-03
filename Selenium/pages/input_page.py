from selenium.webdriver.common.by import By
from pages.base_page import BasePage
from selenium.webdriver.common.keys import Keys

class InputPage(BasePage):
    PAGE_URL = "/elements/input/simple"

    INPUT_TEXT = (By.NAME, 'text_string')
    RESULT_TEXT = (By.ID, 'result-text')

    def input_text_and_submit(self, text):
        input_field = self.find(self.INPUT_TEXT)
        input_field.send_keys(text)
        input_field.send_keys(Keys.ENTER)

    def has_class(self, class_name: str) -> bool:
        element = self.find(self.INPUT_TEXT)
        classes = element.get_attribute("class").split()
        return class_name in classes