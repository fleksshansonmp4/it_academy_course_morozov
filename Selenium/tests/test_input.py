from pages.input_page import InputPage

def test_input_page(driver):
    input_page = InputPage(driver)
    input_page.open()
    input_page.input_text_and_submit("a")
    assert input_page.has_class("is-invalid")