import time

from appium.webdriver.common.appiumby import AppiumBy
from selenium.common import NoSuchElementException

from core.platform import get_platform

from core.platform_locator import PlatformLocator


def get_text(element):
    platform = get_platform()

    if platform == "android":
        return (
                element.get_attribute("text")
                or element.get_attribute("contentDescription")
        )

    elif platform == "ios":
        return (
                element.get_attribute("value")
                or element.get_attribute("label")
                or element.get_attribute("name")
        )

    else:
        raise ValueError(f"Unsupported platform: {platform}")


class BasePage:

    BACK_BUTTON = PlatformLocator(
        android = (AppiumBy.XPATH, "//android.widget.FrameLayout//android.view.View/*[2]/preceding-sibling::*[1]/android.view.View"),
        ios = (AppiumBy.XPATH, "//XCUIElementTypeWindow/XCUIElementTypeOther/*/*/*/XCUIElementTypeOther[2]/*[2]/*[2]/*[2]/*[2]")
    )

    def __init__(self, driver):
        self.driver = driver

    def click(self, locator):
        self.driver.find_element(*locator()).click()

    def find(self, locator):
        return self.driver.find_element(*locator())

    def send_keys(self, locator, value):
        self.driver.find_element(*locator()).send_keys(value)

    def click_back_button(self):
        self.driver.find_element(*self.BACK_BUTTON()).click()

    def assert_page_opened(self, locator):
        time.sleep(2)
        try:
            self.driver.find_element(*locator())
        except NoSuchElementException:
            raise AssertionError(f"Страница не открыта")

    def check_text_field(self, locator, expected_text):
        try:
            element = self.find(locator)
        except NoSuchElementException:
            raise AssertionError(f"Элемент {locator} не найден на странице!")

        actual_text = get_text(element)
        assert actual_text == expected_text, f"Ожидалось: '{expected_text}', найдено: '{actual_text}'"
