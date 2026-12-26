import allure
from playwright.sync_api import Page
from pages.customer_preferences_page import CustomerPreferencesPage
from pages.main_page import MainPage

@allure.suite("Навигация")
@allure.title("Нажатие на лого переводит на главную страницу")
def test_click_header_logo_redirects_to_homepage(page: Page):
    customer_preferences_page = CustomerPreferencesPage(page)
    main_page = MainPage(page)

    customer_preferences_page.open_and_check()
    customer_preferences_page.header.click_on_logo()
    main_page.check_page()
