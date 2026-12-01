from playwright.sync_api import expect

def test_enable_button(disabled_button_page):
    disabled_button_page.open()
    disabled_button_page.select_button_state("Enabled")
    disabled_button_page.click_button_submit()
    expect(disabled_button_page.result_text).to_have_text("Submitted")

def test_disable_button(disabled_button_page):
    disabled_button_page.open()
    expect(disabled_button_page.button_submit).to_be_disabled()