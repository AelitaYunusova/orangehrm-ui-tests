from locators.login_locators import LoginLocators
from pages.base_page import BasePage


class LoginPage(BasePage):
    PATH = "/web/index.php/auth/login"

    def open(self, path: str = PATH) -> None:
        last_error: Exception | None = None
        for _ in range(3):
            try:
                super().open(path)
                self.wait_visible(LoginLocators.USERNAME)
                return
            except Exception as error:
                last_error = error
        raise AssertionError(
            f"Не удалось открыть страницу логина: {last_error}"
        ) from last_error

    def login(self, username: str, password: str) -> None:
        self.wait_visible(LoginLocators.USERNAME)
        self.fill(LoginLocators.USERNAME, username)
        self.fill(LoginLocators.PASSWORD, password)
        self.click(LoginLocators.SUBMIT)
        self.wait_spinner_gone()

    def error_message(self) -> str:
        return self.text_of(LoginLocators.ERROR_MESSAGE)

    def is_opened(self) -> bool:
        return self.is_visible(LoginLocators.USERNAME)

    def login_as_admin(self) -> None:
        self.login(self.testdata["valid.username"], self.testdata["valid.password"])

    def login_with_invalid_credentials(self) -> None:
        self.login(self.testdata["invalid.username"], self.testdata["invalid.password"])

    def should_be_opened(self) -> None:
        assert self.is_opened(), "Страница логина не открыта"

    def should_show_invalid_credentials_error(self) -> None:
        actual = self.error_message()
        expected = self.testdata["login.error"]
        assert actual == expected, f"Ожидали ошибку '{expected}', получили '{actual}'"
