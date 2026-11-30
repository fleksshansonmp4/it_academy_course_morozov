from time import sleep

from _pytest._code import source
from playwright.sync_api import Page, expect, sync_playwright
import time

#Inputs
def test_inputs_positive(page: Page):
    page.goto("https://www.qa-practice.com/elements/input/simple")
    page.locator("#id_text_string").fill("ab")
    page.locator("#id_text_string").press("Enter")

    result = page.locator("#result-text").inner_text()
    assert result == "ab"
    time.sleep(2)

def test_inputs_negative(page: Page):
    page.goto("https://www.qa-practice.com/elements/input/simple")
    page.locator("#id_text_string").fill("a")
    page.locator("#id_text_string").press("Enter")

    error = page.locator('#error_1_id_text_string').count()
    assert error > 0
    time.sleep(1)


#Buttons
def test_buttons_positive(page: Page):
    page.goto("https://www.qa-practice.com/elements/button/simple")
    page.locator("#submit-id-submit").click()

    result = page.locator("#result-text").text_content()
    assert result == "Submitted"
    time.sleep(1)

def test_buttons_negative(page: Page):
    page.goto("https://www.qa-practice.com/elements/button/simple")
    page.locator("#submit-id-submit").hover()

    result = page.locator("#result-text").count()
    assert result == 0
    time.sleep(1)


#Checkbox
def test_checkbox_positive(page: Page):
    page.goto("https://www.qa-practice.com/elements/checkbox/single_checkbox")

    page.locator("[name = 'checkbox']").check()
    page.locator("[name = 'submit']").click()

    assert page.locator("[name = 'result']").count() > 0
    time.sleep(1)


def test_checkbox_negative(page: Page):
    page.goto("https://www.qa-practice.com/elements/checkbox/single_checkbox")

    page.locator("[name = 'submit']").click()

    assert page.locator("[name = 'result']").count() == 0
    time.sleep(1)


#Select
def test_select_positive(page: Page):
    page.goto("https://www.qa-practice.com/elements/select/single_select")
    page.locator("[name = 'choose_language']").select_option("Python")
    page.locator("[name = 'submit']").click()

    assert page.locator("#result-text").inner_text() == "Python"
    sleep(1)

def test_select_negative(page: Page):
    page.goto("https://www.qa-practice.com/elements/select/single_select")
    page.locator("[name = 'choose_language']").select_option("")
    page.locator("[name = 'submit']").click()

    assert page.locator("[name = 'result']").count() == 0
    sleep(1)


#New tab
def test_net_tab_positive(page: Page):
    page.goto("https://www.qa-practice.com/elements/new_tab/link")
    with page.expect_popup() as popup_info:
        page.locator("#new-page-link").click()

    new_page = popup_info.value

    expect(new_page).to_have_url("https://www.qa-practice.com/elements/new_tab/new_page")
    time.sleep(1)

def test_net_tab_negative(page: Page):
    page.goto("https://www.qa-practice.com/elements/new_tab/button")
    initial_count = len(page.context.pages)

    page.locator("#new-page-button").hover()

    assert len(page.context.pages) == initial_count
    time.sleep(1)


#Text area
def test_text_area_positive(page: Page):
    page.goto("https://www.qa-practice.com/elements/textarea/single")
    page.locator("#id_text_area").fill("aaaaaaaaaaaa")
    page.locator("#submit-id-submit").click()

    assert page.locator("#result-text").inner_text() == "aaaaaaaaaaaa"
    time.sleep(1)

def test_text_area_negative(page: Page):
    page.goto("https://www.qa-practice.com/elements/textarea/single")
    page.locator("#submit-id-submit").click()

    assert page.locator("#result-text").count() == 0
    time.sleep(1)

#Alerts
def test_alerts_positive(page: Page):
    page.goto("https://www.qa-practice.com/elements/alert/alert")

    def handle_dialog(dialog):
        assert dialog.type == "alert"
        assert "I am an alert!" in dialog.message

    page.once("dialog", handle_dialog)

    page.locator(".a-button").click()

    expect(page.locator("#result")).to_have_text("I am an alert")

    time.sleep(5)

def test_alerts_negative(page: Page):
    page.goto("https://www.qa-practice.com/elements/alert/alert")

    dialog_appeared = False
    def handle_dialog(dialog):
        nonlocal dialog_appeared
        dialog_appeared = True
        dialog.dismiss()  # Закрываем окно, чтобы браузер не завис

    page.on("dialog", handle_dialog)

    page.locator(".a-button").hover()

    assert not dialog_appeared, "Alert появился при наведении курсора, хотя не должен был!"

    time.sleep(5)

#Drag-n-drop
def test_drag_n_drop_positive(page: Page):
    page.goto("https://www.qa-practice.com/elements/dragndrop/boxes")
    source = page.locator("#rect-draggable")
    target = page.locator("#rect-droppable")

    source.hover()
    page.mouse.down()

    target.hover()

    page.mouse.up()
    assert "Dropped!" in target.inner_text()
    time.sleep(5)

def test_drag_n_drop_negative(page: Page):
    page.goto("https://www.qa-practice.com/elements/dragndrop/boxes")
    source = page.locator("#rect-draggable")
    target = page.locator("#req_header")

    source.hover()
    page.mouse.down()

    target.hover()

    page.mouse.up()
    assert "Dropped!" not in target.inner_text()
    time.sleep(5)


def test_iframes_positive(page: Page):
    page.goto("https://www.qa-practice.com/elements/iframe/iframe_page")

    iframe = page.locator("iframe")
    expect(iframe).to_be_visible()

def test_iframe_negative(page: Page):

    page.goto("https://www.qa-practice.com/")
    expect(page.locator("iframe")).to_have_count(0)

def test_popup_positive(page: Page):
    page.goto("https://www.qa-practice.com/elements/popup/modal")

    page.get_by_role("button", name="Launch Pop-Up").click()
    modal = page.get_by_role("dialog")
    expect(modal).to_be_visible()

    modal.locator("#id_checkbox_0").check()
    modal.locator("[type='submit']").click()

    assert "select me or not" in page.locator("#result").inner_text()


def test_popup_negative(page: Page):
    page.goto("https://www.qa-practice.com/elements/popup/modal")

    page.get_by_role("button", name="Launch Pop-Up").click()
    modal = page.get_by_role("dialog")
    expect(modal).to_be_visible()

    modal.locator("#id_checkbox_0").check()
    modal.locator("text='Close'").click()

    assert page.locator("#result").count() == 0
