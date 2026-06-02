import allure

from core.platform_locator import PlatformLocator
from appium.webdriver.common.appiumby import AppiumBy

from pages.base_page import BasePage


class WelcomePage(BasePage):
    SCREEN_IMAGE = PlatformLocator(
        android=(AppiumBy.XPATH, "//android.widget.ImageView"),
        ios=(AppiumBy.XPATH, "//XCUIElementTypeScrollView/following-sibling::XCUIElementTypeImage")
    )

    SCREEN_DESCRIPTION = PlatformLocator(
        android=(AppiumBy.XPATH, "//android.widget.ImageView/following-sibling::*[1]"),
        ios=(AppiumBy.XPATH, "//XCUIElementTypeScrollView/following-sibling::XCUIElementTypeStaticText")
    )

    GET_STARTED_BUTTON = PlatformLocator(
        android=(AppiumBy.XPATH, "//android.widget.Button[1]"),
        ios=(AppiumBy.XPATH, "//XCUIElementTypeScrollView/following-sibling::XCUIElementTypeButton[1]")
    )

    HAVE_ACCOUNT_BUTTON = PlatformLocator(
        android=(AppiumBy.XPATH, "//android.widget.Button[2]"),
        ios=(AppiumBy.XPATH, "//XCUIElementTypeScrollView/following-sibling::XCUIElementTypeButton[2]")
    )

    @allure.step("Navigate to Create account screen")
    def navigate_to_create_account(self):
        self.click(self.GET_STARTED_BUTTON)

    @allure.step("Navigate to Login screen")
    def navigate_to_login(self):
        self.click(self.HAVE_ACCOUNT_BUTTON)
