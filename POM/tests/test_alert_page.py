from playwright.sync_api import expect
from playwright.sync_api import TimeoutError as PlaywrightTimeoutError

def test_alert_appears_with_correct_text(alert_page):
    alert_page.open()
    alert_page.alert_confirm_ok()
    alert_page.button_click()
    expect(alert_page.result).to_have_text("Ok")

def test_without_click(alert_page):
    alert_page.open()
    import pytest
    with pytest.raises(PlaywrightTimeoutError):
        with alert_page.page.expect_event("dialog", timeout=1000):
            alert_page.page.wait_for_timeout(100)