import uuid
import pytest
from playwright.sync_api import BrowserType, Page
from config import settings
from utils.allure_attach import attach_html, attach_screenshot, attach_selenoid_video


# === 1. КОНФИГУРАЦИЯ PYTEST ===
def pytest_configure(config):
    config.option.browser = [settings.browser]


# === 2. ЖИЗНЕННЫЙ ЦИКЛ БРАУЗЕРА И СТРАНИЦЫ ===
@pytest.fixture(scope="session")
def browser_context_args(browser_context_args):
    return {
        **browser_context_args,
        "base_url": settings.base_url,
    }


@pytest.fixture
def video_name() -> str:
    return f"{uuid.uuid4()}.mp4"


@pytest.fixture
def browser(video_attachment, browser_type: BrowserType, browser_type_launch_args, video_name: str):
    if settings.is_selenoid:
        ws_url = settings.build_selenoid_ws_endpoint(video_name)
        browser = browser_type.connect(ws_url)
    else:
        launch_args = {**browser_type_launch_args, "headless": settings.headless}
        browser = browser_type.launch(**launch_args)

    yield browser

    browser.close()


@pytest.fixture
def page(browser, browser_context_args):
    context = browser.new_context(**browser_context_args)
    context.set_default_timeout(settings.timeout)
    page = context.new_page()

    yield page

    if settings.is_selenoid:
        page.wait_for_timeout(1000)

    context.close()


# === 3. АРТЕФАКТЫ ALLURE ПРИ ПАДЕНИИ ===
@pytest.fixture
def video_attachment(request, video_name: str):
    yield
    if settings.is_selenoid:
        video_url = settings.build_selenoid_video_url(video_name)
        attach_selenoid_video(video_url, settings.selenoid_access_key)


# === 4. ДЕТЕКТОР ПАДЕНИЯ ТЕСТА И СКРИНШОТЫ (ХУК) ===
def is_test_failed(request: pytest.FixtureRequest) -> bool:
    return hasattr(request.node, "rep_call") and request.node.rep_call.failed


@pytest.hookimpl(tryfirst=True, hookwrapper=True)
def pytest_runtest_makereport(item, call):
    outcome = yield
    rep = outcome.get_result()
    setattr(item, f"rep_{rep.when}", rep)

    if rep.when == "call" and rep.failed and "page" in item.funcargs:
        page: Page = item.funcargs["page"]
        attach_screenshot(page)
        attach_html(page)