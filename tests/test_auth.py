from playwright.sync_api import Page, expect

def test_signing_with_invalid_email_shows_error_message(page: Page):
    page.goto("/business/register/org/landing")
    expect(page.get_by_test_id("businessEmail-field-id")).to_be_visible()
    page.get_by_role("textbox", name="Enter an email").fill("viktorkin0511gmail.com")
    page.get_by_role("button", name="Get started").click()
    expect(page.get_by_role("alert", name="Please enter a valid email"))
