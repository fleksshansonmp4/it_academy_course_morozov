from playwright.sync_api import expect
import time

def test_pop_ip_checked(pop_up_page):
    pop_up_page.open()
    pop_up_page.launch_pop_up()
    pop_up_page.checkbox_pop_up_modal()
    expect(pop_up_page.text_result).to_have_text("select me or not")

def test_pop_up_close(pop_up_page):
    pop_up_page.open()
    pop_up_page.launch_pop_up()
    pop_up_page.close_pop_up_modal()
    expect(pop_up_page.text_result).to_have_count(0)