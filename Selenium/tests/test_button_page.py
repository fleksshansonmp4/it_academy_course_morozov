from pages.button_page import ButtonPage

def test_button_page(driver):
    button_page = ButtonPage(driver)
    button_page.open()
    button_page.press_click_btn()
    assert button_page.return_text() == "Submitted"