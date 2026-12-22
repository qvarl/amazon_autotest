import allure
from playwright.sync_api import Page, expect


class BusinessRegisterPage:
    PATH = "/business/register/org/landing"

    def __init__(self, page: Page) -> None:
        self.page = page
        self.email_field = page.get_by_test_id("businessEmail-field-id")
        self.email_textbox = page.get_by_role("textbox", name="Enter an email")
        self.get_started_button = page.get_by_role("button", name="Get started")
        self.invalid_email_alert = page.get_by_text("valid email address")

    @allure.step("Открыть страницу: /business/register/org/landing")
    def open_and_check(self) -> BusinessRegisterPage:
        self.page.goto(self.PATH)
        expect(self.email_field).to_be_visible()
        return self

    @allure.step("Ввести и применить емейл: {email}")
    def enter_email(self, email: str) -> BusinessRegisterPage:
        self.email_textbox.fill(email)
        self.get_started_button.click()
        return self

    @allure.step("Проверить появление алерта о невалидном емейл")
    def check_invalid_email_alert(self) -> BusinessRegisterPage:
        expect(self.invalid_email_alert).to_be_visible()
        return self
