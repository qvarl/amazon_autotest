import allure
from playwright.sync_api import Page, expect
from pytest_playwright.pytest_playwright import page

from components.header import HeaderComponent
import re


class MainPage:
    PATH = "/"

    def __init__(self, page: Page) -> None:
        self.page = page
        self.header = HeaderComponent(page)
        self.window_container = page.locator("#gwm-window-container")
        self.searchbox = page.get_by_role("searchbox", name="Amazon")

    @allure.step("Открыть главную страницу")
    def open_and_check(self) -> MainPage:
        self.page.goto(self.PATH)
        # expect(self.lop_section).to_be_visible()
        return self

    @allure.step("Проверить, что открыта главная страница")
    def check_page(self) -> MainPage:
        expect(self.window_container).to_be_visible()
        return self

    @allure.step("Ввести и применить поисковой запрос: {search_query}")
    def enter_search_query(self, search_query: str) -> MainPage:
        self.searchbox.fill(search_query)
        self.searchbox.press("Enter")
        return self

    @allure.step("Проверить, что в урле есть значение: {search_query}")
    def check_url(self, search_query: str) -> MainPage:
        expect(self.page).to_have_url(re.compile(rf"k={search_query}"))
        return self

    @allure.step("Проверить, что в хединге есть значение: {search_query}")
    def check_heading(self, search_query: str) -> MainPage:
        expect(
            self.page.get_by_role("heading", name=search_query).filter(
                has=self.page.locator(".a-size-base"))).to_be_visible()
        return self

    @allure.step("Проверить, что был найден товар с id: {search_query}")
    def check_product_by_id(self, search_query: str) -> MainPage:
        expect(self.page.locator(f'[data-asin="{search_query}"]')).to_be_visible()
        return self
