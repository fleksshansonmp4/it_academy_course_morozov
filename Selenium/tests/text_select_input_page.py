from pages.select_input_page import SelectInputText

def test_input_page(driver):
    input_page = SelectInputText(driver)
    input_page.open()
    input_page.text_input("Python")
    input_page.press_click_btn()
    assert input_page.return_text() == "Python"