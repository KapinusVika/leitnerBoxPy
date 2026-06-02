import allure

class TestWelcomeScreen:

    @allure.id("001")
    @allure.title("Check Welcome page details and navigation to login page and create account page")
    def test_check_welcome_screen(self, welcome_page, asserts, texts):
        welcome_page.assert_page_opened(welcome_page.SCREEN_IMAGE)
        asserts.check_text_field(
            welcome_page.SCREEN_DESCRIPTION,
            texts["welcome_screen"]["journey_text"]
        )

        asserts.check_text_field(
            welcome_page.GET_STARTED_BUTTON,
            texts["welcome_screen"]["signup_button"]
        )

        asserts.check_text_field(
            welcome_page.HAVE_ACCOUNT_BUTTON,
            texts["welcome_screen"]["login_button"]
        )
        (welcome_page.navigate_to_login())
        welcome_page.click_back_button()
        welcome_page.assert_page_opened(welcome_page.SCREEN_IMAGE)
        welcome_page.navigate_to_create_account()
        welcome_page.click_back_button()
        welcome_page.assert_page_opened(welcome_page.SCREEN_IMAGE)