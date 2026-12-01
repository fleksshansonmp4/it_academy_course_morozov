from playwright.sync_api import expect

def test_select_python(select_page):
    select_page.open()
    select_page.choose_lang("Python")
    select_page.submit_click()
    expect(select_page.text_result).to_have_text("Python")

def test_none_select(select_page):
    select_page.open()
    select_page.submit_click()
    expect(select_page.text_result).to_have_count(0)