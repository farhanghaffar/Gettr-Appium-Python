import os

from selenium.common import NoSuchElementException, TimeoutException


from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from tests.app.utils.locators import Locators
from tests.app.utils.look_up import LookBy
from tests.app.utils.timers import TimeOut
from tests.app.pages.base.login_page import LoginPage


class IOSLoginPage(LoginPage):
    def __init__(self, *, driver, logger, **kwargs):
        super().__init__(driver=driver, logger=logger, **kwargs)

    def handle_alert_if_present(self, timeout: TimeOut = TimeOut.TEN_SECONDS):
        self.wait_for_content_to_load(timeout)

        try:
            WebDriverWait(self.driver, timeout).until(EC.alert_is_present())
            self.driver.switch_to.alert.accept()
            self.logger.info("iOS alert accepted after content load")
        except Exception:
            self.logger.info("No iOS alert found — continuing")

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

    def validate_instant_account_signin(self, env="local"):
        """
        Validate instant account sign-in.
        :param platform: str -> "android" or "ios"
        :param env: str -> optional, defaults to "local"
        """
        locator = self.create_instant_account_heading
        if env.lower() == "local":
            locator = self.signin_with_instant_account
        instant_account_signin_button = self.get_element(locator)
        assert instant_account_signin_button.is_displayed(), (
            "Sign In button not displayed on screen"
        )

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
