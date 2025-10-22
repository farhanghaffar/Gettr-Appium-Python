import os

from selenium.common import NoSuchElementException, TimeoutException

from tests.app.pages.base.login_page import LoginPage
from tests.app.utils.constants import INSTANT_ACCOUNT_HEADING
from tests.app.utils.locators import Locators
from tests.app.utils.look_up import LookBy
from tests.app.utils.messages import LOGIN_PAGE_LOAD


class AndroidLoginPage(LoginPage):
    def __init__(self, *, driver, logger, **kwargs):
        super().__init__(driver=driver, logger=logger, **kwargs)

        # Initialize all locators as class attributes
        self.create_instant_account_heading = Locators(
            '//*[@content-desc="Create Instant Account"]', LookBy.XPATH
        )
        self.signin_with_instant_account = Locators(
            '//*[@content-desc="Create Instant Account"]', LookBy.XPATH
        )
        self.login_link = Locators(
            '//android.view.View[@content-desc="Log in"]', LookBy.XPATH
        )
        self.login_with_credentials_button = Locators(
            "Log in with Phone, Email or Username", LookBy.ACCESSIBILITY_ID
        )
        self.login_with_email = Locators(
            '//android.view.View[contains(@content-desc, "Email / Username")]',
            LookBy.XPATH,
        )
        self.email_input = Locators(
            "(//android.widget.EditText[1]/android.widget.EditText)[1]", LookBy.XPATH
        )
        self.password_input = Locators("(//android.widget.EditText)[3]", LookBy.XPATH)

        self.login_button = Locators(
            '(//android.view.View[@content-desc="Log In"])[2]', LookBy.XPATH
        )
        self.reminder_button = Locators(
            '//android.view.View[@content-desc="Remind me later"]', LookBy.XPATH
        )
        self.live_section = Locators("live", LookBy.ACCESSIBILITY_ID)

        # Toggle Buttons and Send Code
        self.login_with_one_time_code_toggle = Locators(
            '//android.view.View[@content-desc="Log in with one-time code"]',
            LookBy.XPATH,
        )
        self.login_with_password_toggle = Locators(
            '//android.view.View[@content-desc="Log in with password"]', LookBy.XPATH
        )
        self.send_code_button = Locators(
            '//android.view.View[@content-desc="Send Code"]', LookBy.XPATH
        )
        self.forgot_password_link = Locators(
            '//android.view.View[@content-desc="Forgot password"]', LookBy.XPATH
        )

        # Reset Password Page Elements
        self.reset_password_heading = Locators(
            '//android.view.View[@content-desc="Reset Password"]', LookBy.XPATH
        )
        self.enter_email_text = Locators(
            '//android.view.View[@content-desc="Please enter your email address."]',
            LookBy.XPATH,
        )
        self.verification_code_text = Locators(
            '//android.view.View[@content-desc="We’ll send you a verification code."]',
            LookBy.XPATH,
        )
        self.reset_send_code_button = Locators(
            '//android.view.View[@content-desc="Send Code"]', LookBy.XPATH
        )

        self.login_error_message = Locators(
            '//android.view.View[contains(@content-desc, "Sorry, your username or password is incorrect")]',
            LookBy.XPATH,
        )
        self.password_length_error_message = Locators(
            '//android.view.View[@content-desc="id_error\nPassword must be between 6 to 128 characters."]',
            LookBy.XPATH,
        )
        self.invalid_account_error_message = Locators(
            '//android.view.View[@content-desc="id_error\nSorry, there was no account with that information."]',
            LookBy.XPATH,
        )
        self.dont_allow_notification_button = Locators(
            "com.android.permissioncontroller:id/permission_deny_button", LookBy.ID
        )
        self.dont_allow_notification = Locators(
            '//*[@text="Don’t allow"]', LookBy.XPATH
        )

    def close_notification_popup_if_exists(self):
        try:
            elements = self.get_elements(self.dont_allow_notification)
            if len(elements) > 0:
                elements[0].click()
        except (NoSuchElementException, TimeoutException):
            pass

    def validate_instant_account_signin(self, env="local"):
        """
        Validate instant account sign-in.
        :param platform: str -> "android" or "ios"
        :param env: str -> optional, defaults to "local"
        """
        instant_account_heading = self.get_element_text_by_attribute(
            self.create_instant_account_heading, "content-desc"
        )
        assert instant_account_heading == INSTANT_ACCOUNT_HEADING, LOGIN_PAGE_LOAD

    def is_instant_account_visible(self, env="local") -> bool:
        if env == "local":
            return self.is_element_visible(self.signin_with_instant_account)
        else:
            return self.is_element_visible(self.create_instant_account_heading)

    def click_instant_account(self, platform: str):
        if platform == "ios":
            self.click_element(self.signin_with_instant_account)
        else:
            self.click_element(self.create_instant_account_heading)

    def login_user(self, platform):
        self.wait_until_visible_with_retry(self.dont_allow_notification_button)
        self.wait_and_click_element(self.dont_allow_notification_button)
        self.click_element(self.login_link)
        self.click_element(self.login_with_email)
        self.set_element_text(self.email_input, os.getenv("EMAIL_USER"))
        password_input = self.get_element(self.password_input)
        password_input.click()
        self.set_element_text(self.password_input, os.getenv("PASSWORD"))
        self.click_element(self.login_button)
        self.wait_and_click_element(self.reminder_button)
        self.wait_for_content_to_load()

    def validate_reset_password_page_elements(self):
        """Validate all required elements are present on reset password page"""
        # Verify Reset Password heading
        reset_heading = self.get_element(self.reset_password_heading)
        assert reset_heading.is_displayed(), "Reset Password heading is not displayed"

        # Verify email instruction text
        email_text = self.get_element(self.enter_email_text)
        assert email_text.is_displayed(), "Enter email address text is not displayed"

        # Verify verification code text
        verification_text = self.get_element(self.verification_code_text)
        assert verification_text.is_displayed(), (
            "Verification code text is not displayed"
        )

        # Verify Send Code button
        send_code_btn = self.get_element(self.reset_send_code_button)
        assert send_code_btn.is_displayed(), "Send Code button is not displayed"

    def perform_complete_login(self, home_page):
        """Handle complete user login process with credentials and home page validation"""
        import os

        self.validate_instant_account_signin(self.is_ios)
        self.click_element(self.login_link)
        # self.click_element(self.login_with_credentials_button)
        self.click_element(self.login_with_email)
        self.logger.info("✓ Navigated to login with credentials")

        self.set_element_text(self.email_input, os.getenv("EMAIL_USER"))
        password_input = self.get_element(self.password_input)
        password_input.click()
        self.set_element_text(self.password_input, os.getenv("PASSWORD"))
        self.click_element(self.login_button)
        self.logger.info("✓ Login credentials entered and submitted")

        self.wait_and_click_element(self.reminder_button)
        self.wait_for_content_to_load()
        assert home_page.wait_for_home_page_load(), "Home page did not load properly"
        self.logger.info("✓ Successfully logged in and home page loaded")

        home_page.handle_banner_notifications()
