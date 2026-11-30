import pytest


def pytest_addoption(parser):
    parser.addoption(
        "--browser",
        action="store",
        default=None,
        help="yandex или chrome",
    )
    parser.addoption(
        "--headless",
        action="store",
        default=None,
        help="true или false; перекрывает config.properties",
    )
    parser.addoption("--base-url", action="store", default=None, help="Базовый URL приложения")


@pytest.hookimpl(tryfirst=True, hookwrapper=True)
def pytest_runtest_makereport(item, call):
    outcome = yield
    report = outcome.get_result()
    setattr(item, "rep_" + report.when, report)
