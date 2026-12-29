import allure
from playwright.sync_api import Page
from pages.main_page import MainPage
from data.item_data import get_random_id

@allure.suite("Поиск")
@allure.title("Поиск продукта по его ID озвращает релевантный результат")
def test_search_product_by_id_returns_relevant_results(page: Page):
    main_page = MainPage(page)
    item_id = get_random_id()
    (
        main_page
        .open_and_check()
        .header.enter_search_query(item_id)
        .check_url(item_id)
        .check_heading(item_id)
        .check_product_by_id(item_id)
    )
