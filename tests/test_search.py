from playwright.sync_api import Page, expect
import re

def test_search_product_returns_relevant_results(page: Page):
    page.goto("/")
    page.get_by_role("searchbox", name="Amazon").fill("B0B5F9SZW7")
    page.get_by_role("searchbox", name="Amazon").press("Enter")
    page.get_by_role("searchbox", name="Amazon").press("Enter")
    expect(page).to_have_url(re.compile(rf"k=B0B5F9SZW7"))
    expect(
        page.get_by_role("heading", name="B0B5F9SZW7").filter(has=page.locator(".a-size-base"))).to_be_visible()

    expect(page.locator(f'[data-asin="B0B5F9SZW7"]')).to_be_visible()
