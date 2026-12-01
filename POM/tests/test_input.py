from playwright.sync_api import expect

def test_input_valid_text(input_page):
    input_page.open()
    input_page.fill_string("aaaaaa")
    input_page.press_button("Enter")
    expect(input_page.result).to_have_text("aaaaaa")

def test_input_invalid_text(input_page):
    input_page.open()
    input_page.fill_string("a")
    input_page.press_button("Enter")
    expect(input_page.result).to_have_count(0)