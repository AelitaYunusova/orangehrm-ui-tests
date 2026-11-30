import pytest

from core.driver_factory import create_driver
from core.properties_loader import PROJECT_ROOT


@pytest.fixture
def driver(request, config):
    web_driver = create_driver(config)
    try:
        yield web_driver
    finally:
        failed = getattr(request.node, "rep_call", None)
        if failed is not None and failed.failed:
            screenshots_dir = PROJECT_ROOT / "reports" / "screenshots"
            screenshots_dir.mkdir(parents=True, exist_ok=True)
            screenshot_path = screenshots_dir / f"{request.node.name}.png"
            web_driver.save_screenshot(str(screenshot_path))
        try:
            web_driver.quit()
        except Exception:
            pass
