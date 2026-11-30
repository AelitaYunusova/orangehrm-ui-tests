from locators.dashboard_locators import DashboardLocators
from locators.menu_locators import MenuLocators
from pages.base_page import BasePage


class DashboardPage(BasePage):
    def is_opened(self) -> bool:
        return self.is_visible(DashboardLocators.HEADER)

    def header_text(self) -> str:
        return self.text_of(DashboardLocators.HEADER)

    def logout(self) -> None:
        self.click(DashboardLocators.USER_MENU)
        self.click(DashboardLocators.LOGOUT)
        self.wait_spinner_gone()

    def should_be_opened(self) -> None:
        assert self.is_opened(), "Дашборд не открыт"
        actual = self.header_text()
        expected = self.testdata["dashboard.header"]
        assert actual == expected, f"Ожидали заголовок '{expected}', получили '{actual}'"

    def open_pim(self) -> None:
        self.click(MenuLocators.PIM)
        self.wait_spinner_gone()

    def open_admin(self) -> None:
        self.click(MenuLocators.ADMIN)
        self.wait_spinner_gone()
