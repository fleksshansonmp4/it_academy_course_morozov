import pytest
from playwright.sync_api import expect
from playwright.sync_api import TimeoutError as PlaywrightTimeoutError

def test_new_tab_page(new_tab_page):
    new_tab_page.open()
    new_page = new_tab_page.click_link()
    expect(new_page).to_have_url("https://www.qa-practice.com/elements/new_tab/new_page")

def test_hover_link(new_tab_page):
    new_tab_page.open()
    with pytest.raises(PlaywrightTimeoutError):
        with new_tab_page.page.context.expect_page(timeout=2000):
            new_tab_page.hover_link()