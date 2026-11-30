from selenium.webdriver.common.by import By


class MenuLocators:
    ADMIN = (By.CSS_SELECTOR, "a[href*='/admin/viewAdminModule']")
    PIM = (By.CSS_SELECTOR, "a[href*='/pim/viewPimModule']")
