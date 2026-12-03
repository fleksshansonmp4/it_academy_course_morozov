from pages.checkbox_page import CheckboxPage

def test_button_page(driver):
    checkbox_page = CheckboxPage(driver)
    checkbox_page.open()
    checkbox_page.checkbox_checked()
    checkbox_page.submit_click()
    assert checkbox_page.result_take_text() == "select me or not"