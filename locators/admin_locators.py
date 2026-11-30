from selenium.webdriver.common.by import By


class AdminLocators:
    HEADER = (By.CSS_SELECTOR, "h6.oxd-topbar-header-breadcrumb-module")
    USERNAME = (
        By.XPATH,
        "//label[normalize-space()='Username']/../following-sibling::div//input",
    )
    SEARCH_BUTTON = (By.XPATH, "//button[normalize-space()='Search']")
    RESET_BUTTON = (By.XPATH, "//button[normalize-space()='Reset']")
    TABLE_CARD = (By.CSS_SELECTOR, ".oxd-table-card")

    @staticmethod
    def table_text(value: str) -> tuple:
        return (
            By.XPATH,
            f"//div[@class='oxd-table-card']//div[contains(normalize-space(), '{value}')]",
        )
