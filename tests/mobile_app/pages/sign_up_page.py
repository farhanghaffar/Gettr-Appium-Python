from tests.mobile_app.pages.login_page import LoginPage
from tests.mobile_app.utils.locators import Locators
from tests.mobile_app.utils.look_up import LookBy
import random
from tests.mobile_app.utils.timers import TimeOut
import string

class SignUpPage(LoginPage):
    def __init__(self):
        super().__init__()

    @property
    def sign_up_with_credentials_button(self):
        return Locators('Sign up with Phone or Email', LookBy.ACCESSIBILITY_ID) if self.is_ios else Locators(
            '//android.view.View[@content-desc="Sign up with Phone or Email"]',
            LookBy.XPATH)

    @property
    def sign_up_link(self):
        return Locators(u'Sign\u00A0up\u00A0for\u00A0GETTR', LookBy.ACCESSIBILITY_ID) if self.is_ios else Locators(
            u'Sign\u00A0up\u00A0for\u00A0GETTR',
            LookBy.ACCESSIBILITY_ID)

    @property
    def next_button(self):
        return Locators('id_primary_button\nNext', LookBy.ACCESSIBILITY_ID) if self.is_ios else Locators(
                'Next, id_primary_button\nNext',
                LookBy.ACCESSIBILITY_ID)


    @property
    def start_exploring(self):
        return Locators('Start Exploring', LookBy.ACCESSIBILITY_ID) if self.is_ios else Locators(
            'Start Exploring',
            LookBy.ACCESSIBILITY_ID)

    @property
    def sign_up_with_email(self):
        return Locators('//XCUIElementTypeStaticText[contains(@name ,"Email")]', LookBy.XPATH) if self.is_ios else Locators(
            '//android.view.View[contains(@content-desc, "Email")]',
            LookBy.XPATH)

    @property
    def email_tab(self):
        return Locators('Email',LookBy.ACCESSIBILITY_ID) if self.is_ios else Locators(
            'Email',
            LookBy.ACCESSIBILITY_ID)

    @property
    def phone_number_field(self):
        return Locators('//XCUIElementTypeOther[contains(@name, "Phone Number")]', LookBy.XPATH) if self.is_ios else Locators(
            '//android.widget.Button[contains(@content-desc,"+")]/following-sibling::*[1]',
            LookBy.XPATH)

    @property
    def phone_number_input(self):
        return Locators('//XCUIElementTypeTextField', LookBy.XPATH) if self.is_ios else Locators(
            '//android.widget.Button[contains(@content-desc,"+")]/following-sibling::*[1]',
            LookBy.XPATH)


    @property
    def sign_up_with_phone(self):
        return Locators('Phone', LookBy.ACCESSIBILITY_ID) if self.is_ios else Locators(
            'Phone',
            LookBy.ACCESSIBILITY_ID)

    @property
    def sign_up_with_social_media(self):
        return Locators('Sign up with your social media', LookBy.ACCESSIBILITY_ID) if self.is_ios else Locators(
            'Sign up with your social media',
            LookBy.ACCESSIBILITY_ID)

    @property
    def invalid_phone_characters_error(self):
        """
        Locator for phone number error message (iOS & Android).
        """
        return Locators(
            '//XCUIElementTypeStaticText[contains(@name, "Sorry, only numbers (0-9) are allowed")]',
            LookBy.XPATH
        ) if self.is_ios else Locators(
            '//android.view.View[@content-desc="id_error\nSorry, only numbers (0-9) are allowed"]',
            LookBy.XPATH
        )

    @property
    def invalid_phone_number_error(self):
        """
        Locator for 'Invalid phone number' error popup (iOS & Android).
        """
        return Locators(
            '//XCUIElementTypeStaticText[contains(@name, "Invalid phone number")]',
            LookBy.XPATH
        ) if self.is_ios else Locators(
            'id_error\nInvalid phone number. Please try another one.',
            LookBy.ACCESSIBILITY_ID
        )

    @property
    def invalid_email_error(self):
        """
        Locator for 'Invalid email address' error popup (iOS & Android).
        """
        return Locators(
            '//XCUIElementTypeStaticText[contains(@name, "Please enter a valid email address.")]',
            LookBy.XPATH
        ) if self.is_ios else Locators(
            '//android.view.View[contains(@content-desc, "Please enter a valid email address.")]',
            LookBy.XPATH
        )

    def fetch_error_text(self, locator,platform):
        """
        Fetch error text from element and return only the clean message.
        """
        if platform == "android":
            text = self.get_element_text_by_attribute(locator, "content-desc")
            # usually comes like: "id_error\nSorry, only numbers (0-9) are allowed"
            text = text.split("\n")[-1]
        else:
            text = self.get_element_text(locator)
            text = text.split("\n")[-1]

        return text

    @property
    def google_logo(self):
        return Locators('google-oauth2', LookBy.ACCESSIBILITY_ID) if self.is_ios else Locators(
            'google-oauth2',
            LookBy.ACCESSIBILITY_ID)

    @property
    def sign_up_email_input(self):
        return Locators('//XCUIElementTypeTextField[2]', LookBy.XPATH) if self.is_ios else Locators(
            '(//android.widget.EditText/android.widget.EditText)[last()]',
            LookBy.XPATH)

    @property
    def send_code(self):
        return Locators('Send Code', LookBy.ACCESSIBILITY_ID) if self.is_ios else Locators(
            'Send Code',
            LookBy.ACCESSIBILITY_ID)

    @property
    def verification_code_field(self):
        if self.is_ios:
            return Locators('type == "XCUIElementTypeTextField"', LookBy.IOS_PREDICATE)
        else:
            return Locators("//android.widget.EditText", LookBy.XPATH)

    @property
    def username_text_field(self):
        return Locators('id_username_field', LookBy.ACCESSIBILITY_ID) if self.is_ios else Locators(
            '(//android.widget.FrameLayout[@resource-id="android:id/content"]/android.widget.FrameLayout/android.widget.FrameLayout/android.view.View/android.view.View/android.view.View/android.view.View[2]/android.view.View/android.widget.EditText/android.widget.EditText)[1]',
            LookBy.XPATH)

    @property
    def next_button_sign_up(self):
        return Locators('Next', LookBy.ACCESSIBILITY_ID) if self.is_ios else Locators(
            'Next',
            LookBy.ACCESSIBILITY_ID)

    @property
    def username_value(self):
        return Locators('(//XCUIElementTypeTextField)[2]', LookBy.XPATH) if self.is_ios else Locators(
            '(//android.widget.FrameLayout[@resource-id="android:id/content"]/android.widget.FrameLayout/android.widget.FrameLayout/android.view.View/android.view.View/android.view.View/android.view.View[2]/android.view.View/android.widget.EditText/android.widget.EditText)[1]',
            LookBy.XPATH)

    @property
    def password_value(self):
        return Locators('(//XCUIElementTypeTextField)[3]', LookBy.XPATH) if self.is_ios else Locators(
            '(//android.widget.FrameLayout[@resource-id="android:id/content"]/android.widget.FrameLayout/android.widget.FrameLayout/android.view.View/android.view.View/android.view.View/android.view.View[2]/android.view.View/android.widget.EditText/android.widget.EditText)[1]',
            LookBy.XPATH)

    @property
    def password_input(self):
        return Locators('//XCUIElementTypeSecureTextField', LookBy.XPATH) if self.is_ios else Locators(
            '(//android.widget.FrameLayout[@resource-id="android:id/content"]/android.widget.FrameLayout/android.widget.FrameLayout/android.view.View/android.view.View/android.view.View/android.view.View[2]/android.view.View/android.widget.EditText/android.widget.EditText)[1]',
            LookBy.XPATH)

    @property
    def clear_user_field(self):
        return Locators(
            '//XCUIElementTypeApplication[@name="GETTR"]/XCUIElementTypeWindow[1]/XCUIElementTypeOther/XCUIElementTypeOther/XCUIElementTypeOther/XCUIElementTypeOther/XCUIElementTypeOther/XCUIElementTypeOther/XCUIElementTypeOther/XCUIElementTypeOther[2]/XCUIElementTypeOther[2]/XCUIElementTypeOther[3]/XCUIElementTypeOther[2]/XCUIElementTypeImage',
            LookBy.XPATH
        ) if self.is_ios else Locators('//android.widget.FrameLayout[@resource-id="android:id/content"]/android.widget.FrameLayout/android.widget.FrameLayout/android.view.View/android.view.View/android.view.View/android.view.View[2]/android.view.View/android.widget.ImageView[1]',
           LookBy.XPATH)

    @property
    def view_password(self):
        return Locators(
            '//XCUIElementTypeApplication[@name="GETTR"]/XCUIElementTypeWindow[1]/XCUIElementTypeOther/XCUIElementTypeOther/XCUIElementTypeOther/XCUIElementTypeOther/XCUIElementTypeOther/XCUIElementTypeOther/XCUIElementTypeOther/XCUIElementTypeOther[2]/XCUIElementTypeOther[2]/XCUIElementTypeOther[3]/XCUIElementTypeImage[2]',
            LookBy.XPATH
        ) if self.is_ios else Locators(
            '//android.widget.FrameLayout[@resource-id="android:id/content"]/android.widget.FrameLayout/android.widget.FrameLayout/android.view.View/android.view.View/android.view.View/android.view.View[2]/android.view.View/android.widget.ImageView[1]',
            LookBy.XPATH)

    def generate_custom_username(self):
        number_part = random.randint(1000000, 99999999)
        length = random.randint(1, 10)
        random_str = ''.join(random.choices(string.ascii_letters + string.digits, k=length))
        username = f"testqa_{number_part}_{random_str}"
        return username

    @property
    def verification_popup_locator(self):
        return Locators(
            '//XCUIElementTypeImage[contains(@name, "Verification code sent. Please check your email.")]',
            LookBy.XPATH,
            time_out=TimeOut.THREE_SECONDS,
        ) if self.is_ios else Locators(
            '//android.view.View[@content-desc="Verification Code"]',
            LookBy.XPATH,
            time_out=TimeOut.THREE_SECONDS
        )

    @property
    def verification_phone_popup_locator(self):
        return Locators(
            '//XCUIElementTypeImage[contains(@name, "Verification code sent. Please check your phone.")]',LookBy.XPATH,
            time_out=TimeOut.THREE_SECONDS,
        ) if self.is_ios else Locators(
            '//android.view.View[@content-desc="Verification Code"]',
            LookBy.XPATH,
            time_out=TimeOut.THREE_SECONDS
        )






