import pytest
from playwright.sync_api import Page

from pages.input_page import InputPage
from pages.button_disabled_page import ButtonDisabledPage
from pages.checkbox_page import CheckBoxPage
from pages.select_page import SelectPage
from pages.new_tab_page import NewTabPage
from pages.text_area_page import TextAreaPage
from pages.alert_page import AlertPage
from pages.drag_n_drop_page import DragNDropPage
from pages.iframe_page import IFramePage
from pages.pop_up_page import PopUpPage

@pytest.fixture()
def input_page(page: Page):
    return InputPage(page)

@pytest.fixture()
def disabled_button_page(page: Page):
    return ButtonDisabledPage(page)

@pytest.fixture()
def checkbox_page(page: Page):
    return CheckBoxPage(page)

@pytest.fixture()
def select_page(page: Page):
    return SelectPage(page)

@pytest.fixture()
def new_tab_page(page: Page):
    return NewTabPage(page)
@pytest.fixture()
def text_area_page(page: Page):
    return TextAreaPage(page)

@pytest.fixture()
def alert_page(page: Page):
    return AlertPage(page)

@pytest.fixture()
def drag_n_drop_page(page: Page):
    return DragNDropPage(page)

@pytest.fixture()
def iframe_page(page: Page):
    return IFramePage(page)

@pytest.fixture()
def pop_up_page(page: Page):
    return PopUpPage(page)