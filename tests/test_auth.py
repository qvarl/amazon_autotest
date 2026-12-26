import allure
import pytest
from playwright.sync_api import Page
from data.user_data import get_invalid_emails
from pages.business_register_page import BusinessRegisterPage

@allure.suite("Авторизация")
@allure.title("Ошибка при вводе невалидного email")
@pytest.mark.parametrize("email", get_invalid_emails())
def test_signing_with_invalid_email_shows_error_message(page: Page, email: str):
    business_register_page = BusinessRegisterPage(page)
    (
        business_register_page
        .open_and_check()
        .enter_email(email)
        .check_invalid_email_alert()
    )
