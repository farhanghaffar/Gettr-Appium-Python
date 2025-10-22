import os
from tests.web.utils.look_up import LookBy
from tests.web.utils.locators import Locators
from tests.web.page_objects.base_page import BasePage
from tests.web.utils.constants import LOGIN_BUTTON_TEXT


class LoginPage(BasePage):
    def __init__(self, driver, logger=None):
        super().__init__(driver, logger)

    @property
    def login_button(self):
        return Locators(
            '//*[@id="root"]/div[8]/div[3]/div/div[3]/button[1]/p', LookBy.XPATH
        )

    @property
    def login_with_email(self):
        return Locators(
            '//*[@id="root"]/div[7]/main/div/div/div/div/div[1]/div[2]/div/div[1]/div[1]/form/button/span',
            LookBy.XPATH,
        )

    @property
    def home_page_unique(self):
        return Locators(
            "//div[contains(@class, 'home-page') or contains(@data-testid, 'home') or @data-ai-title='Home | GETTR']",
            LookBy.XPATH,
        )

    @property
    def login_with_password(self):
        return Locators(
            "//span[contains(text(), 'Log in with password')]", LookBy.XPATH
        )

    @property
    def final_login_button(self):
        return Locators(
            "//button[.//span[text()='Log In'] and not(@disabled)]", LookBy.XPATH
        )

    @property
    def password_input(self):
        return Locators("password", LookBy.ID)

    @property
    def email_input(self):
        return Locators("email", LookBy.ID)

    @property
    def homepage_title_locator(self):
        return Locators("//div[@data-ai-title='Home | GETTR']", LookBy.XPATH)

    def get_login_button(self):
        locator = self.login_button
        return self.get_element(locator)

    def get_email_input(self):
        locator = self.email_input
        return self.get_element(locator)

    def enter_user_email(self, email: str):
        email_elem = self.get_email_input()
        self.enter_value_input_field(email_elem, email)

    def enter_user_password(self, password: str):
        password_elem = self.get_password_input()
        self.enter_value_input_field(password_elem, password)

    def get_login_with_email_button(self):
        locator = self.login_with_email
        return self.get_element(locator)

    def is_home_page_loaded(self):
        # Check for the unique homepage <div> with data-ai-title="Home | GETTR"
        locator = self.home_page_unique
        try:
            self.wait_until_visible_with_retry(
                by=locator.by, value=locator.locator, max_attempts=5
            )
            elems = self.get_elements(self.homepage_title_locator)
            if elems:
                self.log("Home page loaded: found data-ai-title='Home | GETTR'")
                return True
            else:
                self.log("Home page NOT loaded: data-ai-title='Home | GETTR' not found")
                return False
        except Exception as e:
            self.log(f"Home page NOT loaded: Exception {e}")
            return False

    def click_login_button(self):
        """Convenience method to click login button"""
        self.get_login_button().click()

    def click_login_with_email(self):
        """Convenience method to click login with email button"""
        self.get_login_with_email_button().click()

    def click_login_with_password(self):
        """Click the 'Log in with password' link or button."""
        elem = self.get_element(self.login_with_password)
        elem.click()

    def get_password_input(self):
        locator = self.password_input
        return self.get_element(locator)

    def enter_password(self, password: str):
        password_elem = self.get_password_input()
        password_elem.clear()
        password_elem.send_keys(password)

    def click_final_login_button(self):
        """Click the enabled 'Log In' button after entering credentials."""
        locator = self.final_login_button
        btn = self.get_element(locator)
        btn.click()

    def check_login_button_text(self):
        login_button = self.get_login_button()
        assert login_button.text == LOGIN_BUTTON_TEXT, (
            f"Login button text should be '{LOGIN_BUTTON_TEXT}' but got '{login_button.text}'"
        )

    def wait_for_login_page(self):
        """Wait for redirection to login page and for email input to appear."""
        self.log("Waiting for login modal and URL redirection...")
        current_url = self.wait_for_url_contains("/login", timeout=10)
        assert f"{self.base_url}/login" in current_url, (
            f"Expected URL to contain login path, but got: {current_url}"
        )
        self.get_email_input()

    def assert_home_page_loaded(self):
        assert self.is_home_page_loaded(), (
            "Home page did not load as expected after login"
        )
