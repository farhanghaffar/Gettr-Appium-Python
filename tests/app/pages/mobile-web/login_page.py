import os

from tests.app.pages.web.base_page import BasePage
from tests.app.utils.locators import Locators
from tests.app.utils.look_up import LookBy
from tests.app.utils.messages import LOGIN_PAGE_LOAD
from tests.app.utils.runtime_config import WEB_LOGIN_URL
from tests.app.utils.timers import TimeOut


class WebLoginPage(BasePage):
    def __init__(self, *, driver, logger, **kwargs):
        super().__init__(driver=driver, logger=logger, **kwargs)
        self.sign_up_with_social_media = Locators(
            "//div[text()='Sign up with your social media']", LookBy.XPATH
        )
        self.login_button = Locators("//button[.//span[text()='Log In']]", LookBy.XPATH)
        self.login_with_credentials_button = Locators(
            '//*[@data-testid="login-credentials"]', LookBy.XPATH
        )
        self.login_with_password = Locators(
            "//span[text()='Log in with password']", LookBy.XPATH
        )
        self.email_input = Locators("email", LookBy.ID)
        self.password_input = Locators("password", LookBy.ID)
        self.invalid_account_error_message = Locators(
            "//div[text()='Sorry, there was no account with that information.']",
            LookBy.XPATH,
        )
        self.open_link(WEB_LOGIN_URL)

    def validate_instant_account_signin(self, env="local"):
        """
        Validate instant account sign-in.
        """
        instant_account_heading = self.get_element_text(self.sign_up_with_social_media)
        assert instant_account_heading == "Sign up with your social media", (
            LOGIN_PAGE_LOAD
        )

    def login_user(self, platform):
        self.wait_until_visible_with_retry(self.sign_up_with_social_media)
        self.click_element(self.sign_up_with_social_media)
        self.click_element(self.login_with_password)
        self.set_element_text(self.email_input, os.getenv("EMAIL_USER"))
        password_input = self.get_element(self.password_input)
        password_input.click()
        self.set_element_text(self.password_input, os.getenv("PASSWORD"))
        self.click_element(self.login_button)
        self.wait_and_click_element(self.reminder_button)
        self.wait_for_content_to_load()

    def load_login_page(self, env):
        self.wait_until_visible_with_retry(self.sign_up_with_social_media)
        self.is_element_visible(self.sign_up_with_social_media, message=LOGIN_PAGE_LOAD)

    def navigate_to_login_with_credentials(self):
        self.click_element(self.sign_up_with_social_media)
        self.click_element(self.login_with_password)

    def login_with_credentials(self, email, password):
        self.set_element_text(self.email_input, email)
        password_input = self.get_element(self.password_input)
        password_input.click()
        self.set_element_text(self.password_input, password)
        self.click_element(self.login_button)
        self.wait_for_content_to_load()
