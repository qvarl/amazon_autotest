import allure
from playwright.sync_api import Page, expect
from components.header import HeaderComponent


class CustomerPreferencesPage:
    PATH = "/customer-preferences/edit"

    def __init__(self, page: Page) -> None:
        self.page = page
        self.header = HeaderComponent(page)
        self.lop_section = page.get_by_test_id("icp-lop-section")
        self.currency_dropdown_container = page.locator("#icp-currency-dropdown-container .a-dropdown-container")
        self.save_button = page.get_by_test_id("icp-save-button")

    @allure.step("Открыть страницу: /customer-preferences/edit")
    def open_and_check(self) -> CustomerPreferencesPage:
        self.page.goto(self.PATH)
        expect(self.lop_section).to_be_visible()
        return self

    @allure.step("Выбрать язык: {language}")
    def choose_language(self, language: str) -> CustomerPreferencesPage:
        self.page.get_by_role("radio", name=language).click()
        return self

    @allure.step("Выбрать валюту: {currency}")
    def choose_currency(self, currency: str) -> CustomerPreferencesPage:
        self.currency_dropdown_container.click()
        self.page.locator(f'a[data-value*="{currency}"]').click()
        return self

    @allure.step("Сохранить настройки")
    def save_preferences(self) -> CustomerPreferencesPage:
        self.save_button.click()
        return self
