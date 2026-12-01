from playwright.sync_api import expect

def test_checkbox_checked(checkbox_page):
    checkbox_page.open()
    checkbox_page.checkbox_state_check()
    checkbox_page.submit_button_click()
    expect(checkbox_page.result_text).to_have_text("select me or not")

def test_checkbox_unchecked(checkbox_page):
    checkbox_page.open()
    expect(checkbox_page.checkbox).not_to_be_checked()