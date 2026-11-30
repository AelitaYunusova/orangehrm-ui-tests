from selenium.webdriver.common.by import By


class PimLocators:
    HEADER = (By.CSS_SELECTOR, "h6.oxd-topbar-header-breadcrumb-module")
    ADD_BUTTON = (By.XPATH, "//button[normalize-space()='Add']")
    FIRST_NAME = (By.NAME, "firstName")
    LAST_NAME = (By.NAME, "lastName")
    EMPLOYEE_ID = (
        By.XPATH,
        "//label[normalize-space()='Employee Id']/../following-sibling::div//input",
    )
    SAVE_BUTTON = (By.XPATH, "//button[normalize-space()='Save']")
    PERSONAL_DETAILS = (By.XPATH, "//h6[normalize-space()='Personal Details']")
    EMPLOYEE_LIST_TAB = (By.XPATH, "//a[normalize-space()='Employee List']")
    SEARCH_BUTTON = (By.XPATH, "//button[normalize-space()='Search']")
    TABLE_CARD = (By.CSS_SELECTOR, ".oxd-table-card")

    @staticmethod
    def table_text(value: str) -> tuple:
        return (
            By.XPATH,
            f"//div[@class='oxd-table-card']//div[contains(normalize-space(), '{value}')]",
        )
