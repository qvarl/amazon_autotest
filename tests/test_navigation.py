from playwright.sync_api import Page, expect

def test_click_header_logo_redirects_to_homepage(page: Page):
    page.goto("/customer-preferences/edit")
    expect(page.get_by_test_id("icp-lop-section")).to_be_visible()
    page.locator("#nav-logo-sprites").click()
    expect(page.locator("#gwm-window-container")).to_be_visible()