from playwright.sync_api import expect

def test_drag_n_drop_confirm(drag_n_drop_page):
    drag_n_drop_page.open()
    drag_n_drop_page.drag_n_drop()
    expect(drag_n_drop_page.target).to_contain_text("Dropped!")

def test_drag_n_drop(drag_n_drop_page):
    drag_n_drop_page.open()
    drag_n_drop_page.drag_not_n_drop()
    expect(drag_n_drop_page.target).not_to_contain_text("Dropped!")