from pathlib import Path
from typing import Literal
from urllib.parse import urlencode
from pydantic_settings import BaseSettings, SettingsConfigDict
from pydantic import model_validator

ALLOWED_BROWSERS = {
    "chromium": ("1.66.0", "1.65.2", "1.65.2-min"),
    "firefox": ("1.65.2", "1.66.0"),
    "webkit": "1.66.0",
}
ALLOWED_RESOLUTION = {
    "1920x1080x24",
    "1366x768x24"
}


class Settings(BaseSettings):
    base_url: str = "https://www.amazon.com"
    browser: Literal["chromium", "firefox", "webkit"] = "chromium"
    browser_version: str = "1.66.0"
    screen_resolution: str = "1920x1080x24"
    headless: bool = False
    timeout: int = 30000

    # Настройки Selenoid
    is_selenoid: bool = False
    selenoid_host: str = ""
    selenoid_access_key: str = ""

    model_config = SettingsConfigDict(
        env_file=Path(__file__).parent / ".env",
        env_file_encoding="utf-8",
        frozen=True,
    )

    @model_validator(mode="after")
    def validate_browser_and_version(self) -> "Settings":
        if self.browser not in ALLOWED_BROWSERS:
            raise ValueError(f"Неизвестный браузер '{self.browser}'")
        allowed_versions = ALLOWED_BROWSERS[self.browser]
        if self.browser_version not in allowed_versions:
            raise ValueError(
                f"Несовместимая версия '{self.browser_version}' для браузера '{self.browser}'. "
                f"Доступные версии: {', '.join(allowed_versions)}"
            )
        return self

    @model_validator(mode="after")
    def validate_screen_resolution(self) -> "Settings":
        if self.screen_resolution not in ALLOWED_RESOLUTION:
            raise ValueError(f"Неподдерживаемое разрешение '{self.browser}'")
        return self

    def build_selenoid_ws_endpoint(self, video_name: str) -> str:
        options = {
            "name": f"Autotest ({self.browser} {self.browser_version})",
            "sessionTimeout": "60m",
            "screenResolution": self.screen_resolution,
            "enableVNC": "true",
            "enableVideo": "true",
            "videoName": video_name,
            "enableHAR": "false",
            "enableLog": "false",
            "timeZone": "UTC",
            "headless": str(self.headless).lower(),
            "accessKey": self.selenoid_access_key,
        }
        return (f"wss://{self.selenoid_host}/playwright/"
                f"playwright-{self.browser}/{self.browser_version}?{urlencode(options)}")

    def build_selenoid_video_url(self, video_name: str) -> str:
        return f"https://{self.selenoid_host}/video/{video_name}"


settings = Settings()
