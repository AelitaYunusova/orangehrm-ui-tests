import uuid

from selenium.webdriver.support import expected_conditions as EC

from locators.pim_locators import PimLocators
from pages.base_page import BasePage


class PimPage(BasePage):
    def __init__(self, driver, config, testdata=None):
        super().__init__(driver, config, testdata)
        self.created_first_name = ""
        self.created_last_name = ""
        self.created_employee_id = ""

    def should_be_opened(self) -> None:
        actual = self.text_of(PimLocators.HEADER)
        expected = self.testdata["pim.header"]
        assert actual == expected, f"Ожидали раздел '{expected}', получили '{actual}'"

    def open_add_employee_form(self) -> None:
        self.click(PimLocators.ADD_BUTTON)
        self.wait_spinner_gone()
        self.wait_visible(PimLocators.FIRST_NAME)

    def fill_new_employee(self) -> None:
        suffix = uuid.uuid4().hex[:6]
        self.created_first_name = f"{self.testdata['employee.first']}{suffix}"
        self.created_last_name = self.testdata["employee.last"]
        self.fill(PimLocators.FIRST_NAME, self.created_first_name)
        self.fill(PimLocators.LAST_NAME, self.created_last_name)
        self.created_employee_id = suffix
        self.fill(PimLocators.EMPLOYEE_ID, self.created_employee_id)

    def save_employee(self) -> None:
        self.click(PimLocators.SAVE_BUTTON)
        self.wait_spinner_gone()

    def should_open_personal_details(self) -> None:
        self.should_be_visible(
            PimLocators.PERSONAL_DETAILS,
            "После сохранения не открылась карточка сотрудника",
        )
        expected = self.created_first_name

        def _first_name_loaded(driver):
            element = driver.find_element(*PimLocators.FIRST_NAME)
            return (element.get_attribute("value") or "").strip() == expected

        self.wait.until(
            _first_name_loaded,
            message=f"В карточке не загрузилось имя '{expected}'",
        )
        self.wait.until(EC.visibility_of_element_located(PimLocators.PERSONAL_DETAILS))


    def open_employee_list(self) -> None:
        self.click(PimLocators.EMPLOYEE_LIST_TAB)
        self.wait_spinner_gone()

    def search_created_employee(self) -> None:
        self.fill(PimLocators.EMPLOYEE_ID, self.created_employee_id)
        self.click(PimLocators.SEARCH_BUTTON)
        self.wait_spinner_gone()

    def should_find_created_employee(self) -> None:
        self.should_be_visible(
            PimLocators.TABLE_CARD,
            "После поиска не появились записи в списке сотрудников",
        )
        self.should_be_visible(
            PimLocators.table_text(self.created_first_name),
            f"Сотрудник '{self.created_first_name}' не найден в результатах поиска",
        )
