from playwright.sync_api import Page

from pages.business_register_page import BusinessRegisterPage


def test_signing_with_invalid_email_shows_error_message(page: Page):
    business_register_page = BusinessRegisterPage(page)
    email = "viktorkin0511gmail.com"
    (
        business_register_page
        .open_and_check()
        .enter_email(email)
        .check_invalid_email_alert()
    )
