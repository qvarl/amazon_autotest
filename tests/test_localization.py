import allure
from playwright.sync_api import Page
from pages.customer_preferences_page import CustomerPreferencesPage
from pages.main_page import MainPage
from data.preferences_data import get_random_currency, get_random_language

@allure.suite("Локализация")
@allure.title("Изменение языка и валюты отображаются на главной странице")
def test_change_language_and_currency_updates_flyout_displays(page: Page):
    customer_preferences_page = CustomerPreferencesPage(page)
    main_page = MainPage(page)
    language = get_random_language()
    currency = get_random_currency()

    (
        customer_preferences_page
        .open_and_check()
        .choose_language(language)
        .choose_currency(currency)
        .save_preferences()
    )
    main_page.check_page()
    (
        main_page.header
        .hover_on_change_language_and_currency_button()
        .check_radiobutton(language)
        .check_radiobutton(currency)
    )
