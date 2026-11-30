import pytest

from pages.admin_page import AdminPage
from pages.dashboard_page import DashboardPage
from pages.login_page import LoginPage
from pages.pim_page import PimPage


@pytest.fixture
def login_page(driver, config, testdata) -> LoginPage:
    return LoginPage(driver, config, testdata)


@pytest.fixture
def dashboard_page(driver, config, testdata) -> DashboardPage:
    return DashboardPage(driver, config, testdata)


@pytest.fixture
def pim_page(driver, config, testdata) -> PimPage:
    return PimPage(driver, config, testdata)


@pytest.fixture
def admin_page(driver, config, testdata) -> AdminPage:
    return AdminPage(driver, config, testdata)
