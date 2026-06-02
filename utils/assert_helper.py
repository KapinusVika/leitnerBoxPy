from selenium.common.exceptions import NoSuchElementException
from core.platform import get_platform

class AssertUtils:
    def __init__(self, driver):
        self.driver = driver

    def get_element_text(self, element):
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

    def check_text_field(self, locator, expected_text):
        try:
            element = self.driver.find_element(*locator())
        except NoSuchElementException:
            raise AssertionError(f"Элемент {locator} не найден на странице!")

        actual_text = self.get_element_text(element)
        assert actual_text == expected_text, f"Ожидалось: '{expected_text}', найдено: '{actual_text}'"

    def check_element_present(self, locator):
        try:
            self.driver.find_element(*locator())
        except NoSuchElementException:
            raise AssertionError(f"Элемент {locator} не найден на странице!")

    def check_element_not_present(self, locator):
        elements = self.driver.find_element(*locator())
        assert len(elements) == 0, f"Элемент {locator} должен отсутствовать на странице"
