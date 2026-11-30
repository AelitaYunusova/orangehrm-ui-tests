import sys
from pathlib import Path

_PROJECT_ROOT = Path(__file__).resolve().parent.parent
if str(_PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(_PROJECT_ROOT))

from core.pytest_options import pytest_addoption as _addoption
from core.pytest_options import pytest_runtest_makereport as _makereport
from fixtures.config_fixtures import *  # noqa: F401
from fixtures.driver_fixtures import *  # noqa: F401
from fixtures.pages_fixtures import *  # noqa: F401


def pytest_addoption(parser):
    _addoption(parser)


pytest_runtest_makereport = _makereport
