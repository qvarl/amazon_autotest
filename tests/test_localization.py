from playwright.sync_api import Page
from pages.customer_preferences_page import CustomerPreferencesPage
from pages.main_page import MainPage


def test_change_language_and_currency_updates_flyout_displays(page: Page):
    customer_preferences_page = CustomerPreferencesPage(page)
    main_page = MainPage(page)

    (
        customer_preferences_page
        .open_and_check()
        .choose_language("español - ES")
        .choose_currency("CLP")
        .save_preferences()
    )
    main_page.check_page()
    (
        main_page.header
        .hover_on_change_language_and_currency_button()
        .check_radiobutton("español - ES")
        .check_radiobutton("CLP")
    )
