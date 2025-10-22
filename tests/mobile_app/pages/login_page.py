import os

from selenium.common import NoSuchElementException, TimeoutException
from tests.mobile_app.pages.base_page import BasePage
from tests.mobile_app.utils.attempts import Attempts
from tests.mobile_app.utils.constants import INSTANT_ACCOUNT_HEADING, LOGGED_OUT_MESSAGE
from tests.mobile_app.utils.locators import Locators
from tests.mobile_app.utils.look_up import LookBy
from tests.mobile_app.utils.messages import LOGIN_PAGE_LOAD, LOG_OUT
from tests.mobile_app.utils.timers import TimeOut


class LoginPage(BasePage):
    def __init__(self):
        super().__init__()

    @property
    def create_instant_account_heading(self):
        return Locators('Create Instant Account', LookBy.ACCESSIBILITY_ID) if self.is_ios else Locators(
            'Create Instant Account',
            LookBy.ACCESSIBILITY_ID)

    @property
    def signin_with_instant_account(self):
        return Locators('Create Instant Account', LookBy.ACCESSIBILITY_ID) if self.is_ios else Locators(
             '//*[@content-desc="Create Instant Account"]',
            LookBy.XPATH)

    @property
    def login_link(self):
        return Locators('Log in', LookBy.ACCESSIBILITY_ID) if self.is_ios else Locators(
            '//android.view.View[@content-desc="Log in"]',
            LookBy.XPATH)

    @property
    def go_back(self):
        return Locators('//XCUIElementTypeApplication[@name="GETTR"]//XCUIElementTypeImage[1]', LookBy.XPATH) if self.is_ios else Locators(
            '',
            LookBy.XPATH)

    @property
    def info_support_question_mark(self):
        return Locators('//XCUIElementTypeApplication[@name="GETTR"]//XCUIElementTypeImage[2]', LookBy.XPATH) if self.is_ios else Locators(
            '//android.view.View[@content-desc="Log in"]',
            LookBy.XPATH)

    @property
    def gettr_logo(self):
        return Locators('//XCUIElementTypeApplication[@name="GETTR"]//XCUIElementTypeImage[3]', LookBy.XPATH) if self.is_ios else Locators(
            '',
            LookBy.XPATH)

    @property
    def login_with_your_social_media(self):
        return Locators('Log in with your social media', LookBy.ACCESSIBILITY_ID) if self.is_ios else Locators(
            '',
            LookBy.XPATH)

    @property
    def google_link(self):
        return Locators('google-oauth2', LookBy.ACCESSIBILITY_ID) if self.is_ios else Locators(
            '',
            LookBy.XPATH)

    @property
    def apple_link(self):
        return Locators('apple', LookBy.ACCESSIBILITY_ID) if self.is_ios else Locators(
            '',
            LookBy.XPATH)

    @property
    def more_link(self):
        return Locators('More', LookBy.ACCESSIBILITY_ID) if self.is_ios else Locators(
            '',
            LookBy.XPATH)

    @property
    def or_partition(self):
        return Locators('OR', LookBy.ACCESSIBILITY_ID) if self.is_ios else Locators(
            '',
            LookBy.XPATH)

    @property
    def log_in_with_phone_or_email(self):
        return Locators('Log in with Phone Or Email', LookBy.ACCESSIBILITY_ID) if self.is_ios else Locators(
            '',
            LookBy.XPATH)

    @property
    def phone(self):
        return Locators('Phone', LookBy.ACCESSIBILITY_ID) if self.is_ios else Locators(
            '',
            LookBy.XPATH)

    @property
    def email_or_username(self):
        return Locators('Email / Username', LookBy.ACCESSIBILITY_ID) if self.is_ios else Locators(
            '',
            LookBy.XPATH)

    @property
    def number_dropdown(self):
        return Locators('//XCUIElementTypeWindow//XCUIElementTypeImage[2]', LookBy.XPATH) if self.is_ios else Locators(
            '',
            LookBy.XPATH)

    @property
    def phone_number_input(self):
        return Locators('Phone Number', LookBy.ACCESSIBILITY_ID) if self.is_ios else Locators(
            '',
            LookBy.XPATH)

    @property
    def send_code_button(self):
        return Locators('Send Code', LookBy.ACCESSIBILITY_ID) if self.is_ios else Locators(
            '',
            LookBy.XPATH)

    @property
    def having_trouble_logging_in(self):
        return Locators('Having trouble logging in?', LookBy.ACCESSIBILITY_ID) if self.is_ios else Locators(
            '',
            LookBy.XPATH)

    @property
    def login_issue_support_text(self):
        return Locators("If you're having an issue logging in for GETTR, visit our support page down below.", LookBy.ACCESSIBILITY_ID) if self.is_ios else Locators(
            '',
            LookBy.XPATH)

    @property
    def help_centre_button(self):
        return Locators("Help Center", LookBy.ACCESSIBILITY_ID) if self.is_ios else Locators(
            '',
            LookBy.XPATH)

    @property
    def cancel_button(self):
        return Locators("Cancel", LookBy.ACCESSIBILITY_ID) if self.is_ios else Locators(
            '',
            LookBy.XPATH)

    @property
    def login_go_back(self):
        return Locators('//XCUIElementTypeApplication[@name="GETTR"]//XCUIElementTypeImage', LookBy.XPATH) if self.is_ios else Locators(
            '(//android.view.View[@content-desc="Log In"]//preceding-sibling::android.widget.ImageView)[1]',
            LookBy.XPATH)
    
    @property
    def reset_go_back(self):
        return Locators('//XCUIElementTypeApplication[@name="GETTR"]//XCUIElementTypeImage', LookBy.XPATH) if self.is_ios else Locators(
            '(//android.view.View[@content-desc="Reset Password"]//preceding-sibling::android.widget.ImageView)[1]',
            LookBy.XPATH)
    
    @property
    def login_heading(self):
        return Locators('//XCUIElementTypeOther[@name="Log In"]', LookBy.XPATH) if self.is_ios else Locators(
            '(//android.view.View[contains(@content-desc,"Log In")])[1]',
            LookBy.XPATH)

    @property
    def login_phone(self):
        return Locators('Phone\nTab 1 of 2', LookBy.ACCESSIBILITY_ID) if self.is_ios else Locators(
            '//android.view.View[contains(@content-desc,"Phone")]',
            LookBy.XPATH)

    @property
    def login_email_or_username(self):
        return Locators('Email / Username\nTab 2 of 2', LookBy.ACCESSIBILITY_ID) if self.is_ios else Locators(
            '//android.view.View[contains(@content-desc,"Email / Username")]',
            LookBy.XPATH)

    @property
    def email_address_or_username_input(self):
        return Locators('Email address or username', LookBy.ACCESSIBILITY_ID) if self.is_ios else Locators(
            '(//android.widget.EditText[1]/android.widget.EditText)[1]',
            LookBy.XPATH)

    @property
    def password_input_field(self):
        return Locators('Password', LookBy.ACCESSIBILITY_ID) if self.is_ios else Locators(
            '(//android.widget.EditText)[3]',
            LookBy.XPATH)

    @property
    def show_password_icon(self):
        return Locators('//XCUIElementTypeApplication[@name="GETTR"]//XCUIElementTypeImage', LookBy.XPATH) if self.is_ios else Locators(
            '//android.view.View[@content-desc="Forgot password"]//preceding-sibling::android.widget.ImageView',
            LookBy.XPATH)

    @property
    def forgot_password_button(self):
        return Locators('Forgot password', LookBy.ACCESSIBILITY_ID) if self.is_ios else Locators(
            '//android.view.View[@content-desc="Forgot password"]',
            LookBy.XPATH)

    @property
    def login_button_on_email_or_username_tab(self):
        return Locators('//XCUIElementTypeStaticText[@name="Log In"]', LookBy.XPATH) if self.is_ios else Locators(
            '//android.view.View[@content-desc="Log In"]',
            LookBy.XPATH)

    @property
    def log_in_with_one_time_code(self):
        return Locators('Log in with one-time code', LookBy.ACCESSIBILITY_ID) if self.is_ios else Locators(
            '//android.view.View[@content-desc="Log in with one-time code"]',
            LookBy.XPATH)

    @property
    def sign_up_button_on_email_or_username_tab(self):
        return Locators('Sign up', LookBy.ACCESSIBILITY_ID) if self.is_ios else Locators(
            '//android.view.View[@content-desc="Sign up"]',
            LookBy.XPATH)

    @property
    def do_not_have_account_label(self):
        return Locators("id_login_do_not_have_an_account\nDon't have an account?", LookBy.ACCESSIBILITY_ID) if self.is_ios else Locators(
            "id_login_do_not_have_an_account\nDon't have an account?",
            LookBy.ACCESSIBILITY_ID)

    @property
    def login_email_button(self):
        return Locators('Email\nTab 2 of 2', LookBy.ACCESSIBILITY_ID) if self.is_ios else Locators(
            'Email\nTab 2 of 2',
            LookBy.ACCESSIBILITY_ID)

    @property
    def email_address_input(self):
        return Locators('Email address', LookBy.ACCESSIBILITY_ID) if self.is_ios else Locators(
            '//android.widget.EditText[@hint="Email address or username"]',
            LookBy.XPATH)

    @property
    def log_in_with_password_link(self):
        return Locators('Log in with password', LookBy.ACCESSIBILITY_ID) if self.is_ios else Locators(
            '//android.view.View[@content-desc="Log in with password"]',
            LookBy.XPATH)

    @property
    def login_with_credentials_button(self):
        return Locators('Log in with Phone, Email or Username', LookBy.ACCESSIBILITY_ID) if self.is_ios else Locators(
            'Log in with Phone, Email or Username',
            LookBy.ACCESSIBILITY_ID)

    @property
    def login_with_email(self):
        return Locators('//*[contains(@label, "Email / Username")]', LookBy.XPATH) if self.is_ios else Locators(
            '//android.view.View[contains(@content-desc, "Email / Username")]',
            LookBy.XPATH)

    @property
    def email_input(self):
        return Locators('Email address or username', LookBy.ACCESSIBILITY_ID) if self.is_ios else Locators(
            '(//android.widget.EditText[1]/android.widget.EditText)[1]',
            LookBy.XPATH)

    @property
    def password_input(self):
        return Locators('Password', LookBy.ACCESSIBILITY_ID) if self.is_ios else Locators(
            '(//android.widget.EditText)[3]',
            LookBy.XPATH)

    @property
    def get_ios_password_input_value(self):
        # Locate the secure password text field
        password_input_value = self.get_element_text(Locators("(//XCUIElementTypeSecureTextField)[1]", LookBy.XPATH))
        return password_input_value

    @property
    def login_button(self):
        return Locators('name == "Log In" AND label == "Log In" AND value == "Log In"', LookBy.IOS_PREDICATE) if self.is_ios else Locators(
            '(//android.view.View[@content-desc="Log In"])[2]',
            LookBy.XPATH)

    @property
    def reminder_button(self):
        return Locators('Remind me later', LookBy.ACCESSIBILITY_ID) if self.is_ios else Locators(
            '//android.view.View[@content-desc="Remind me later"]',
            LookBy.XPATH)

    @property
    def live_section(self):
        return Locators('live', LookBy.ACCESSIBILITY_ID) if self.is_ios else Locators(
            'live',
            LookBy.ACCESSIBILITY_ID)

    # Toggle Buttons and Send Code
    @property
    def login_with_one_time_code_toggle(self):
        """Toggle button for one-time code login"""
        return Locators('Log in with one-time code', LookBy.ACCESSIBILITY_ID) if self.is_ios else Locators(
            '//android.view.View[@content-desc="Log in with one-time code"]',
            LookBy.XPATH)

    @property
    def login_with_password_toggle(self):
        """Toggle button for password login"""
        return Locators('Log in with password', LookBy.ACCESSIBILITY_ID) if self.is_ios else Locators(
            '//android.view.View[@content-desc="Log in with password"]',
            LookBy.XPATH)

    @property
    def sign_up_for_gettr(self):
        """Send Code button"""
        return Locators('Sign up for GETTR', LookBy.ACCESSIBILITY_ID) if self.is_ios else Locators(
            '//android.view.View[@content-desc="Send Code"]',
            LookBy.XPATH)

    @property
    def forgot_password_link(self):
        """Forgot password link"""
        return Locators('Forgot password', LookBy.ACCESSIBILITY_ID) if self.is_ios else Locators(
            '//android.view.View[@content-desc="Forgot password"]',
            LookBy.XPATH)

    # Reset Password Page Elements
    @property
    def reset_password_heading(self):
        """Reset Password page heading"""
        return Locators('Reset Password', LookBy.ACCESSIBILITY_ID) if self.is_ios else Locators(
            '//android.view.View[@content-desc="Reset Password"]',
            LookBy.XPATH)

    @property
    def enter_email_text(self):
        """Please enter your email address text"""
        return Locators('Please enter your email address.', LookBy.ACCESSIBILITY_ID) if self.is_ios else Locators(
            '//android.view.View[@content-desc="Please enter your email address."]',
            LookBy.XPATH)

    @property
    def verification_code_text(self):
        """We'll send you a verification code text"""
        return Locators('//XCUIElementTypeStaticText[contains(@name, "We’ll send you a verification code.")]', LookBy.XPATH) if self.is_ios else Locators(
            '//android.view.View[@content-desc="We’ll send you a verification code."]',
            LookBy.XPATH)

    @property
    def reset_send_code_button(self):
        """Send Code button on reset password page"""
        return Locators('Send Code', LookBy.ACCESSIBILITY_ID) if self.is_ios else Locators(
            '//android.view.View[@content-desc="Send Code"]',
            LookBy.XPATH)

    @property
    def login_error_message(self):
        """Error message for invalid login credentials"""
        return Locators('//XCUIElementTypeStaticText[contains(@name, "Sorry, your username or password is incorrect") and contains(@name, "Please try again")]', LookBy.XPATH) if self.is_ios else Locators(
            '//android.view.View[contains(@content-desc, "Sorry, your username or password is incorrect")]',
            LookBy.XPATH)

    @property
    def password_length_error_message(self):
        """Error message for password less than 6 characters"""
        return Locators('//XCUIElementTypeStaticText[contains(@name, "Password must be between 6 to 128 characters.")]', LookBy.XPATH) if self.is_ios else Locators(
            '//android.view.View[@content-desc="id_error\nPassword must be between 6 to 128 characters."]',
            LookBy.XPATH)

    @property
    def invalid_account_error_message(self):
        """Error message for invalid account/email"""
        return Locators('//XCUIElementTypeStaticText[contains(@name, "Sorry, there was no account with that information.")]', LookBy.XPATH) if self.is_ios else Locators(
            '//android.view.View[contains(@content-desc,"id_error\nSorry, there was no account with that information.")]',
            LookBy.XPATH)

    @property
    def dont_allow_notification_button(self):
        return Locators('', LookBy.XPATH) if self.is_ios else Locators(
            'com.android.permissioncontroller:id/permission_deny_button',
            LookBy.ID)

    @property
    def dont_allow_notification(self):
        return Locators('//*[@label="Don’t allow"]', LookBy.XPATH) if self.is_ios else Locators('//*[@text="Don’t allow"]',LookBy.XPATH)

    @property
    def please_enter_your_email_address(self):
        return Locators('Please enter your email address.', LookBy.ACCESSIBILITY_ID) if self.is_ios else Locators(
            '',
            LookBy.XPATH)

    @property
    def we_will_send_you_a_verification_codes(self):
        return Locators('We’ll send you a verification code.', LookBy.ACCESSIBILITY_ID) if self.is_ios else Locators(
            '',
            LookBy.XPATH)

    @property
    def reset_password(self):
        return Locators('Reset Password', LookBy.ACCESSIBILITY_ID) if self.is_ios else Locators(
            '',
            LookBy.XPATH)

    def close_notification_popup_if_exists(self):
        try:
            elements = self.get_elements(self.dont_allow_notification)
            if len(elements) > 0:
                elements[0].click()
        except (NoSuchElementException, TimeoutException):
            pass

    def validate_instant_account_signin(self, platform, env="local"):
        """
        Validate instant account sign-in.
        :param platform: str -> "android" or "ios"
        :param env: str -> optional, defaults to "local"
        """
        if platform == "android":
            instant_account_heading = self.get_element_text_by_attribute(
                self.create_instant_account_heading, "content-desc"
            )
            assert instant_account_heading == INSTANT_ACCOUNT_HEADING, LOGIN_PAGE_LOAD
        else:
            if env.lower() == "local":
                instant_account_signin_button = self.get_element(self.signin_with_instant_account)
                assert instant_account_signin_button.is_displayed(), "Sign In button not displayed on screen"
            else:
                instant_account_signin_button = self.get_element(self.create_instant_account_heading)
                assert instant_account_signin_button.is_displayed(), "Sign In button not displayed on screen"


    def is_instant_account_visible(self,env="local") -> bool:
        if env == "local":
            return self.is_element_displayed(self.signin_with_instant_account)
        else:
            return self.is_element_displayed(self.create_instant_account_heading)

    def click_instant_account(self, platform: str):
        if platform == "ios":
            self.click_element(self.signin_with_instant_account)
        else:
            self.click_element(self.create_instant_account_heading)

    def login_user(self):
        self.click_element(self.login_link)
        self.click_element(self.login_with_email)
        self.set_element_text(self.email_input, os.getenv("EMAIL_USER"))
        password_input = self.get_element(self.password_input)
        password_input.click()
        self.set_element_text(self.password_input, os.getenv("PASSWORD"))
        self.click_element(self.login_button)
        self.wait_and_click_element(self.reminder_button)
        self.wait_for_content_to_load()
 

        # Step 7: Wait for Home Feed
        self.logger.info("📲 Waiting for home feed to load...")
        self.wait_for_content_to_load()
        self.logger.info("🎉 User login workflow completed successfully!")

    def perform_logout_workflow(self, platform,env):
        """
        Perform full logout workflow:
        1. Open sidebar menu → Profile → Settings → Account
        2. Navigate to Account Information and Log Out
        3. Confirm log out action
        4. Validate log out confirmation message
        5. Validate user is redirected back to Sign Up screen
        """

        self.logger.info("🚪 Starting Logout workflow...")

        # 👇 Lazy imports to avoid circular dependency
        from tests.mobile_app.pages.side_bar_menu_page import SideBarMenu
        from tests.mobile_app.pages.settings import Settings
        from tests.mobile_app.pages.account_page import AccountPage
        from tests.mobile_app.pages.sign_up_page import SignUpPage

        side_bar_menu_page = SideBarMenu()
        assert side_bar_menu_page.is_element_displayed(side_bar_menu_page.profile_icon), "❌ Profile icon not visible"
        self.logger.info("✅ Profile icon is visible")

        side_bar_menu_page.click_element(side_bar_menu_page.profile_icon)
        self.logger.info("👉 Clicked on Profile icon")

        side_bar_menu_page.click_element(side_bar_menu_page.settings_tab)
        self.logger.info("⚙️ Navigated to Settings tab")

        settings = Settings()
        settings.click_element(settings.account_tab)
        self.logger.info("👤 Opened Account tab")

        account_page = AccountPage()
        account_page.click_element(account_page.account_information)
        self.logger.info("ℹ️ Opened Account Information page")
        account_page.wait_until_visible_with_retry(account_page.log_out, Attempts.TWO)

        assert account_page.is_element_displayed(account_page.log_out), "❌ Log Out option not visible"
        self.logger.info("✅ Log Out option is visible")

        account_page.click_element(account_page.log_out)
        self.logger.info("🚪 Selected Log Out option")

        account_page.click_element(account_page.do_not_save_and_log_out)
        self.logger.info("🛑 Chose 'Do Not Save & Log Out'")

        # ----- Validate Logout -----
        self.logger.info("🔍 Validating log out confirmation...")
        logged_out_message = account_page.get_element_text_cross_platform(account_page.log_out_pop_up, platform)
        account_page.wait_until_invisible_with_retry(account_page.log_out_pop_up)
        assert logged_out_message == LOGGED_OUT_MESSAGE, LOG_OUT
        self.logger.info(f"✅ Log out confirmation message displayed: '{logged_out_message}'")

        # ----- Validate Redirection -----
        self.logger.info("🔄 Validating user is redirected to Sign Up screen...")
        side_bar_menu_page = SideBarMenu()
        side_bar_menu_page.is_element_displayed(side_bar_menu_page.profile_icon)
        side_bar_menu_page.wait_and_click_element(side_bar_menu_page.profile_icon)
        side_bar_menu_page.click_element(side_bar_menu_page.profile_tab)
        self.wait_for_content_to_load(TimeOut.ONE_SECOND)

        sign_up_page = SignUpPage()
        assert sign_up_page.is_instant_account_visible(env), "❌ User was not redirected to Sign Up screen"
        self.logger.info("🎉 User successfully logged out and redirected to Sign Up screen")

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
        assert verification_text.is_displayed(), "Verification code text is not displayed"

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


