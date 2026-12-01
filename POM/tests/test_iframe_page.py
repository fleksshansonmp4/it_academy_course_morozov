from playwright.sync_api import expect
from playwright.sync_api import TimeoutError as PlaywrightTimeoutError

def test_iframe_is_displayed(iframe_page):
    iframe_page.open()
    expect(iframe_page.iframe).to_be_visible()

def test_iframe_with_text(iframe_page):
    iframe_page.open()
    frame = iframe_page.get_frame()
    expect(frame.locator(".fw-light")).to_contain_text("Album example")
