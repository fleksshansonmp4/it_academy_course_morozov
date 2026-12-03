from pages.textarea_page import TextAreaPage

def test_input_page(driver):
    input_page = TextAreaPage(driver)
    input_page.open()
    input_page.text_area_input("afddasfgasdf")
    input_page.press_click_btn()
    assert input_page.return_text() == "afddasfgasdf"