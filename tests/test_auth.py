from playwright.sync_api import Page

def test_signin_with_invalid_email_shows_error_message(page: Page):
    page.goto("/")
    page.wait_for_timeout(5000)
    # ввести адрес
    # применить
    # Проверить ошибку