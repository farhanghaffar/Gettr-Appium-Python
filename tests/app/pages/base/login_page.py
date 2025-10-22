import os

from selenium.common import NoSuchElementException, TimeoutException

from tests.app.utils.timers import TimeOut
from tests.app.pages.base.base_page import BasePage
from tests.app.utils.constants import INSTANT_ACCOUNT_HEADING
from tests.app.utils.locators import Locators
from tests.app.utils.look_up import LookBy
from tests.app.utils.messages import LOGIN_PAGE_LOAD


class LoginPage(BasePage):
    def __init__(self, *, driver, logger, **kwargs):
        super().__init__(driver=driver, logger=logger, **kwargs)

        self.create_instant_account_heading = Locators(
            "Create Instant Account", LookBy.ACCESSIBILITY_ID
        )
        self.signin_with_instant_account = Locators(
            "Sign In with Instant Account", LookBy.ACCESSIBILITY_ID
        )
        self.login_link = Locators("Log in", LookBy.ACCESSIBILITY_ID)
        self.login_with_credentials_button = Locators(
            "Log in with Phone, Email or Username", LookBy.ACCESSIBILITY_ID
        )
        self.login_with_email = Locators(
            '//android.view.View[contains(@content-desc, "Email / Username")]', LookBy.XPATH
        )
        self.email_input = Locators(
            "(//android.widget.EditText[1]/android.widget.EditText)[1]", LookBy.XPATH
        )
        self.password_input = Locators(
            "(//android.widget.EditText)[3]", LookBy.XPATH
        )
        self.login_button = Locators(
            '(//android.view.View[@content-desc="Log In"])[2]', LookBy.XPATH,
        )
        self.reminder_button = Locators("Remind me later", LookBy.ACCESSIBILITY_ID)
        self.live_section = Locators("live", LookBy.ACCESSIBILITY_ID)
        self.login_with_one_time_code_toggle = Locators(
            "Log in with one-time code", LookBy.ACCESSIBILITY_ID
        )
        self.login_with_password_toggle = Locators(
            "Log in with password", LookBy.ACCESSIBILITY_ID
        )
        self.send_code_button = Locators("Send Code", LookBy.ACCESSIBILITY_ID)
        self.forgot_password_link = Locators("Forgot password", LookBy.ACCESSIBILITY_ID)
        self.reset_password_heading = Locators(
            "Reset Password", LookBy.ACCESSIBILITY_ID
        )
        self.enter_email_text = Locators(
            "Please enter your email address.", LookBy.ACCESSIBILITY_ID
        )
        self.verification_code_text = Locators(
            '//XCUIElementTypeStaticText[contains(@name, "We\'ll send you a verification code.")]',
            LookBy.XPATH,
        )
        self.reset_send_code_button = Locators("Send Code", LookBy.ACCESSIBILITY_ID)
        self.login_error_message = Locators(
            '//XCUIElementTypeStaticText[contains(@name, "Sorry, your username or password is incorrect") and contains(@name, "Please try again")]',
            LookBy.XPATH,
        )
        self.password_length_error_message = Locators(
            '//XCUIElementTypeStaticText[contains(@name, "Password must be between 6 to 128 characters.")]',
            LookBy.XPATH,
        )
        self.invalid_account_error_message = Locators(
            '//XCUIElementTypeStaticText[contains(@name, "Sorry, there was no account with that information.")]',
            LookBy.XPATH,
        )
        self.dont_allow_notification_button = Locators(
            '//*[@text="Don\'t allow" or @content-desc="Don\'t allow"]', LookBy.XPATH
        )
        self.dont_allow_notification = Locators(
            '//*[@label="Don\'t allow"]', LookBy.XPATH
        )

    def handle_alert_if_present(self, timeout: TimeOut = TimeOut.TEN_SECONDS):
        pass

    def validate_instant_account_signin(env):
        pass

    def load_login_page(self, env):
        self.wait_until_visible_with_retry(self.login_link)
        self.handle_alert_if_present()
        self.validate_instant_account_signin(env)

    def navigate_to_login_with_credentials(self):
        self.click_element(self.login_link)
        self.click_element(self.login_with_email)

    def login_with_credentials(self, email, password):
        self.set_element_text(self.email_input, email)
        password_input = self.get_element(self.password_input)
        password_input.click()
        self.set_element_text(self.password_input, password)
        self.click_element(self.login_button)
        self.wait_for_content_to_load()

    @property
    def get_ios_password_input_value(self):
        # Locate the secure password text field
        password_input_value = self.get_element_text(
            Locators("(//XCUIElementTypeSecureTextField)[1]", LookBy.XPATH)
        )
        return password_input_value

    def close_notification_popup_if_exists(self):
        try:
            elements = self.get_elements(self.dont_allow_notification)
            if len(elements) > 0:
                elements[0].click()
        except (NoSuchElementException, TimeoutException):
            pass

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
        if platform == "android":
            self.click_element(self.login_link)
            self.click_element(self.login_with_email)
            self.set_element_text(self.email_input, os.getenv("EMAIL_USER"))
            password_input = self.get_element(self.password_input)
            password_input.click()
            self.set_element_text(self.password_input, os.getenv("PASSWORD"))
            self.click_element(self.login_button)
            self.wait_and_click_element(self.reminder_button)
            self.wait_for_content_to_load()
        else:
            self.wait_until_visible_with_retry(self.login_link)
            self.driver.switch_to.alert.accept()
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
