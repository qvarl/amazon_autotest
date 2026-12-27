from playwright.sync_api import Page, expect
import allure


class HeaderComponent:
    def __init__(self, page: Page) -> None:
        self.page = page
        self.logo = page.locator("#nav-logo-sprites")
        self.nav_flyout = page.locator("#icp-nav-flyout")
        self.change_language_and_currency_button = self.nav_flyout.locator(".nav-flyout-button")

    @allure.step("Кликнуть по лого компании")
    def click_on_logo(self) -> HeaderComponent:
        self.logo.click()
        return self

    @allure.step("Навестись на значок смены языка и валюты для появления выпадающего меню")
    def hover_on_change_language_and_currency_button(self) -> HeaderComponent:
        self.change_language_and_currency_button.hover()
        expect(self.nav_flyout).to_have_class("nav-div nav-active")
        return self

    @allure.step("Проверить, что выбран радиобатон: {option}")
    def check_radiobutton(self, option: str) -> HeaderComponent:
        expect(self.page.get_by_role("dialog")
               .get_by_role("link", name=f"{option}")).to_have_attribute("aria-current", "true")
        return self
