import time
import requests
import allure
from playwright.sync_api import Page


def attach_screenshot(page: Page, name: str = "Screenshot on failure") -> None:
    allure.attach(
        page.screenshot(full_page=True),
        name=name,
        attachment_type=allure.attachment_type.PNG,
    )


def attach_html(page: Page, name: str = "Page source (HTML)") -> None:
    allure.attach(
        page.content(),
        name=name,
        attachment_type=allure.attachment_type.HTML,
    )


def attach_selenoid_video(
        video_url: str,
        access_key: str,
        name: str = "Selenoid Video",
        timeout: float = 10.0,
        poll_interval: float = 0.5,
) -> None:
    auth: tuple[str, str] | None = None
    if ":" in access_key:
        login, password = access_key.split(":", 1)
        auth = (login, password)
    deadline = time.monotonic() + timeout
    last_error: str | Exception | None = None

    while time.monotonic() < deadline:
        try:
            response = requests.get(video_url, auth=auth, timeout=5)
            if response.ok and response.content:
                allure.attach(
                    response.content,
                    name=name,
                    attachment_type=allure.attachment_type.MP4,
                )
                return
            last_error = f"HTTP {response.status_code}"
        except requests.RequestException as e:
            last_error = e

        time.sleep(poll_interval)
    allure.attach(
        f"Не удалось скачать видео с Selenoid за {timeout}с ({video_url}): {last_error}",
        name="Video attach error",
        attachment_type=allure.attachment_type.TEXT,
    )