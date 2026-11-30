from pathlib import Path

from selenium import webdriver
from selenium.webdriver.chrome.options import Options as ChromeOptions
from selenium.webdriver.chrome.service import Service as ChromeService
from webdriver_manager.chrome import ChromeDriverManager


YANDEX_BINARY_CANDIDATES = (
    Path(r"C:\Program Files\Yandex\YandexBrowser\Application\browser.exe"),
    Path(r"C:\Program Files (x86)\Yandex\YandexBrowser\Application\browser.exe"),
    Path.home() / "AppData" / "Local" / "Yandex" / "YandexBrowser" / "Application" / "browser.exe",
)

# Полный номер ChromeDriver из Chrome for Testing (major = Chromium в Яндексе).
# При обновлении Яндекса смотрите Current browser version в ошибке SessionNotCreated
# и подберите ближайший chromedriver: https://googlechromelabs.github.io/chrome-for-testing/
DEFAULT_YANDEX_CHROMEDRIVER = "154.0.8037.92"


def _as_bool(value: str | bool) -> bool:
    if isinstance(value, bool):
        return value
    return str(value).strip().lower() in {"1", "true", "yes", "on"}


def _find_yandex_binary(configured: str | None = None) -> str:
    if configured:
        path = Path(configured)
        if path.is_file():
            return str(path)
        raise FileNotFoundError(f"Яндекс.Браузер не найден по пути: {configured}")
    for candidate in YANDEX_BINARY_CANDIDATES:
        if candidate.is_file():
            return str(candidate)
    raise FileNotFoundError(
        "Яндекс.Браузер не найден. Укажите путь в config.properties: yandex.binary=..."
    )


def _chrome_like_options(headless: bool, binary_location: str | None = None) -> ChromeOptions:
    options = ChromeOptions()
    if binary_location:
        options.binary_location = binary_location
    if headless:
        options.add_argument("--headless=new")
    options.add_argument("--window-size=1920,1080")
    options.add_argument("--disable-gpu")
    options.add_argument("--no-sandbox")
    options.add_argument("--disable-dev-shm-usage")
    options.add_argument("--remote-allow-origins=*")
    return options


def create_driver(config: dict[str, str]) -> webdriver.Remote:
    browser = config.get("browser", "yandex").strip().lower()
    headless = _as_bool(config.get("headless", "false"))

    if browser == "chrome":
        driver = webdriver.Chrome(
            service=ChromeService(ChromeDriverManager().install()),
            options=_chrome_like_options(headless),
        )
    elif browser in {"yandex", "yandexbrowser", "ya"}:
        binary = _find_yandex_binary(config.get("yandex.binary"))
        driver_version = (config.get("yandex.chromedriver") or DEFAULT_YANDEX_CHROMEDRIVER).strip()
        driver = webdriver.Chrome(
            service=ChromeService(ChromeDriverManager(driver_version=driver_version).install()),
            options=_chrome_like_options(headless, binary_location=binary),
        )
    else:
        raise ValueError(
            f"Неподдерживаемый браузер: {browser}. Доступны: yandex, chrome"
        )

    driver.set_page_load_timeout(90)
    if not headless:
        driver.maximize_window()
    return driver
