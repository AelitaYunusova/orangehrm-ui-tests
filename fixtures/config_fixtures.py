import pytest

from core.properties_loader import load_properties


@pytest.fixture(scope="session")
def testdata() -> dict[str, str]:
    return load_properties("testdata.properties")


@pytest.fixture(scope="session")
def config(pytestconfig) -> dict[str, str]:
    data = load_properties("config.properties")
    browser = pytestconfig.getoption("--browser")
    headless = pytestconfig.getoption("--headless")
    base_url = pytestconfig.getoption("--base-url")
    if browser:
        data["browser"] = browser
    if headless is not None:
        data["headless"] = headless
    if base_url:
        data["base_url"] = base_url
    return data
