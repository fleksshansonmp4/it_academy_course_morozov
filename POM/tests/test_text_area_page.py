from playwright.sync_api import expect

def test_text_area_fill_submit(text_area_page):
    text_area_page.open()
    text_area_page.fill_text_area("aafdsagfgfsdgfs")
    text_area_page.submit_click()
    expect(text_area_page.text_result).to_have_text("aafdsagfgfsdgfs")

def test_text_area_empty_submit(text_area_page):
    text_area_page.open()
    text_area_page.submit_click()
    expect(text_area_page.text_result).to_have_count(0)