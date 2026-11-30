from locators.admin_locators import AdminLocators
from pages.base_page import BasePage


class AdminPage(BasePage):
    def should_be_opened(self) -> None:
        actual = self.text_of(AdminLocators.HEADER)
        expected = self.testdata["admin.header"]
        assert actual == expected, f"Ожидали раздел '{expected}', получили '{actual}'"

    def search_admin_user(self) -> None:
        self.fill(AdminLocators.USERNAME, self.testdata["admin.search.username"])
        self.click(AdminLocators.SEARCH_BUTTON)
        self.wait_spinner_gone()

    def should_show_admin_user(self) -> None:
        username = self.testdata["admin.search.username"]
        self.should_be_visible(
            AdminLocators.TABLE_CARD,
            "После поиска не появились записи в списке пользователей",
        )
        self.should_be_visible(
            AdminLocators.table_text(username),
            f"Пользователь '{username}' не найден в результатах поиска",
        )

    def reset_search(self) -> None:
        self.click(AdminLocators.RESET_BUTTON)
        self.wait_spinner_gone()

    def should_reset_username_filter(self) -> None:
        actual = self.value_of(AdminLocators.USERNAME)
        assert actual == "", f"После Reset поле Username должно быть пустым, сейчас '{actual}'"
