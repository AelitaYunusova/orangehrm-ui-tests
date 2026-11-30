from selenium.webdriver.common.by import By


class DashboardLocators:
    HEADER = (By.CSS_SELECTOR, "h6.oxd-topbar-header-breadcrumb-module")
    USER_MENU = (By.CSS_SELECTOR, ".oxd-userdropdown-tab")
    LOGOUT = (By.XPATH, "//a[normalize-space()='Logout']")
    SPINNER = (By.CSS_SELECTOR, ".oxd-loading-spinner")
