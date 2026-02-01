# conftest.py
import pytest
from core.driver_factory import get_driver
from pages.welcome_page import WelcomePage
from utils.assert_helper import AssertUtils
from utils.expected_texts import load_expected_texts

@pytest.fixture
def driver():
    driver_instance = get_driver()
    yield driver_instance
    driver_instance.quit()

@pytest.fixture
def asserts(driver):
    return AssertUtils(driver)

@pytest.fixture
def texts():
    return load_expected_texts()

@pytest.fixture
def welcome_page(driver):
    return WelcomePage(driver)