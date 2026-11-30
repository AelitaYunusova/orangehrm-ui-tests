from selenium.common.exceptions import ElementClickInterceptedException, TimeoutException
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.remote.webdriver import WebDriver
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.wait import WebDriverWait

from locators.dashboard_locators import DashboardLocators


class BasePage:
    def __init__(
        self,
        driver: WebDriver,
        config: dict[str, str],
        testdata: dict[str, str] | None = None,
    ):
        self.driver = driver
        self.config = config
        self.testdata = testdata or {}
        self.base_url = config["base_url"].rstrip("/")
        self.wait = WebDriverWait(driver, int(config.get("explicit_wait", 15)))

    def open(self, path: str = "") -> None:
        url = f"{self.base_url}{path}"
        try:
            self.driver.get(url)
        except TimeoutException:
            pass
        self.wait_spinner_gone()

    def wait_visible(self, locator: tuple):
        return self.wait.until(EC.visibility_of_element_located(locator))

    def wait_clickable(self, locator: tuple):
        return self.wait.until(EC.element_to_be_clickable(locator))

    def wait_spinner_gone(self) -> None:
        try:
            WebDriverWait(self.driver, 2).until(
                EC.presence_of_element_located(DashboardLocators.SPINNER)
            )
            self.wait.until(EC.invisibility_of_element_located(DashboardLocators.SPINNER))
        except TimeoutException:
            return

    def click(self, locator: tuple) -> None:
        self.wait_spinner_gone()
        element = self.wait_clickable(locator)
        try:
            element.click()
        except ElementClickInterceptedException:
            self.driver.execute_script("arguments[0].click();", element)

    def fill(self, locator: tuple, value: str) -> None:
        element = self.wait_visible(locator)
        element.click()
        element.send_keys(Keys.CONTROL, "a")
        element.send_keys(Keys.DELETE)
        element.send_keys(value)

    def text_of(self, locator: tuple) -> str:
        return self.wait_visible(locator).text.strip()

    def is_visible(self, locator: tuple) -> bool:
        try:
            self.wait_visible(locator)
            return True
        except TimeoutException:
            return False

    def value_of(self, locator: tuple) -> str:
        return (self.wait_visible(locator).get_attribute("value") or "").strip()

    def should_be_visible(self, locator: tuple, message: str) -> None:
        assert self.is_visible(locator), message
