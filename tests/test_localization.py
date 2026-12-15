from playwright.sync_api import Page, expect

def test_change_language_and_currency_updates_flyout_displays(page: Page):
    page.goto("/customer-preferences/edit")
    expect(page.get_by_test_id("icp-lop-section")).to_be_visible()
    page.get_by_role("radio", name="español - ES").click()
    page.locator("#icp-currency-dropdown-container .a-dropdown-container").click()
    page.locator('a[data-value*="CLP"]').click()
    page.get_by_test_id("icp-save-button").click()
    expect(page.locator("#gwm-window-container")).to_be_visible()
    page.locator("body").hover()
    page.locator("#icp-nav-flyout .nav-flyout-button").hover()
    expect(page.locator("#icp-nav-flyout")).to_have_class("nav-div nav-active")
    expect(page.get_by_role("link", name="español - ES")).to_have_attribute("aria-current", "true")
    expect(page.get_by_role("link", name="CLP")).to_have_attribute("aria-current", "true")