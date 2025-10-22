from tests.mobile_app.pages.settings import Settings
from tests.mobile_app.utils.locators import Locators
from tests.mobile_app.utils.look_up import LookBy


class AccountPage(Settings):

    @property
    def account_information_tab(self):
        return Locators('(//XCUIElementTypeOther[contains(@name, "Account Information")])[1]',LookBy.XPATH) if self.is_ios else Locators('(//android.view.View[contains(@content-desc, "Account Information")])[1]',LookBy.XPATH)

    @property
    def username_tab(self):
        return Locators('//XCUIElementTypeImage[contains(@name, "Username")]', LookBy.XPATH) if self.is_ios else Locators('//android.widget.ImageView[contains(@content-desc, "Username")]', LookBy.XPATH)

    @property
    def password_tab(self):
        return Locators('//XCUIElementTypeImage[contains(@name, "Password")]',LookBy.XPATH) if self.is_ios else Locators('//android.widget.ImageView[contains(@content-desc, "Password")]', LookBy.XPATH)

    @property
    def phone_tab(self):
        return Locators('//XCUIElementTypeImage[contains(@name, "Phone")]',LookBy.XPATH) if self.is_ios else Locators('//android.widget.ImageView[contains(@content-desc, "Phone")]', LookBy.XPATH)

    @property
    def email_tab(self):
        return Locators('//XCUIElementTypeImage[contains(@name, "Email")]',LookBy.XPATH) if self.is_ios else Locators('//android.widget.ImageView[contains(@content-desc, "Email")]', LookBy.XPATH)
    @property
    def delete_account_tab(self):
        return Locators('(//XCUIElementTypeOther[contains(@name, "Delete Account")])[1]',LookBy.XPATH) if self.is_ios else Locators('(//android.view.View[contains(@content-desc, "Delete Account")])[1]',LookBy.XPATH)

    @property
    def delete_account_heading(self):
        return Locators('//XCUIElementTypeOther[contains(@name, "Delete Account")]', LookBy.XPATH)if self.is_ios else Locators('//android.view.View[contains(@content-desc, "Delete Account")]', LookBy.XPATH)

    @property
    def delete_account_description(self):
        return Locators("This will delete your GETTR account", LookBy.ACCESSIBILITY_ID) if self.is_ios else Locators("This will delete your GETTR account", LookBy.ACCESSIBILITY_ID)

    @property
    def change_password_tab(self):
        return Locators('(//XCUIElementTypeOther[contains(@name, "Change Password")])[1]',LookBy.XPATH) if self.is_ios else Locators('(//android.view.View[contains(@content-desc, "Change Password")])[1]', LookBy.XPATH)

    @property
    def delete_account(self):
        return Locators('//XCUIElementTypeStaticText[@name="Delete Account"]', LookBy.XPATH) if self.is_ios else Locators('(//android.view.View[@content-desc="Delete Account"])[2]',LookBy.XPATH)

    @property
    def verify_account_heading(self):
        return Locators('//XCUIElementTypeOther[@name="Verify Account"]',LookBy.XPATH) if self.is_ios else Locators('(//android.view.View[contains(@content-desc, "Verify Account")])[1]',LookBy.XPATH)

    @property
    def change_password_text(self):
        return Locators('(//XCUIElementTypeStaticText[contains(@name, "To change your password")])[1]',LookBy.XPATH) if self.is_ios else Locators('(//android.view.View[contains(@content-desc, "To change your password")])[1]', LookBy.XPATH)

    @property
    def use_password(self):
        return Locators('(//XCUIElementTypeStaticText[contains(@name, "Use password")])[1]',LookBy.XPATH) if self.is_ios else Locators('Use password', LookBy.ACCESSIBILITY_ID)

    @property
    def send_code_via_email(self):
        return Locators('(//XCUIElementTypeImage[contains(@name, "Send code via email to")])[1]',LookBy.XPATH) if self.is_ios else Locators('//android.widget.ImageView[contains(@content-desc, "Send code via email to")]', LookBy.XPATH)

    @property
    def delete_confirmation_checkbox(self):
        return Locators('Yes, I want to delete this GETTR account and all of its data permanently.',LookBy.ACCESSIBILITY_ID) if self.is_ios else Locators('Yes, I want to delete this GETTR account and all of its data permanently.',LookBy.ACCESSIBILITY_ID)

    @property
    def delete(self):
        return Locators('Delete',LookBy.ACCESSIBILITY_ID) if self.is_ios else Locators('Delete',LookBy.ACCESSIBILITY_ID)

    @property
    def account_information(self):
        return Locators('//XCUIElementTypeOther[contains(@name, "Account Information")]',LookBy.XPATH) if self.is_ios else Locators('(//android.view.View[contains(@content-desc, "Account Information")])[1]',LookBy.XPATH)

    @property
    def log_out(self):
        return Locators('//XCUIElementTypeStaticText[@name="Log Out"]', LookBy.XPATH) if self.is_ios else Locators('Log Out',LookBy.ACCESSIBILITY_ID)

    @property
    def do_not_save_and_log_out(self):
        return Locators("Don't save and log out", LookBy.ACCESSIBILITY_ID) if self.is_ios else Locators("Don't save and log out",LookBy.ACCESSIBILITY_ID)

    @property
    def log_out_pop_up(self):
        return Locators("You logged out", LookBy.ACCESSIBILITY_ID) if self.is_ios else Locators("You logged out",LookBy.ACCESSIBILITY_ID)

    def validate_log_out_message(self, platform, locator):
        if platform == "android":
            text = self.get_element_text_by_attribute(locator, "content-desc")
        else:
            text = self.get_element_text(locator)
        self.wait_until_invisible_with_retry(locator)
        return text

    @property
    def content_privacy_heading(self):
        return Locators('//XCUIElementTypeOther[contains(@name, "Content & Privacy")]',LookBy.XPATH) if self.is_ios else Locators('//android.view.View[contains(@content-desc, "Content & Privacy")]', LookBy.XPATH)

    @property
    def muted_blocked_tab(self):
        return Locators('//XCUIElementTypeOther[contains(@name, "Muted & Blocked")]',LookBy.XPATH) if self.is_ios else Locators('//android.view.View[contains(@content-desc, "Muted & Blocked")]', LookBy.XPATH)

    @property
    def blocked_tab(self):
        return Locators('//XCUIElementTypeStaticText[contains(@name, "Blocked")]',LookBy.XPATH) if self.is_ios else Locators('//android.view.View[contains(@content-desc, "Blocked")]', LookBy.XPATH)

    @property
    def muted_tab(self):
        return Locators('//XCUIElementTypeOther[contains(@name, "Muted")]', LookBy.XPATH) if self.is_ios else Locators('//android.view.View[contains(@content-desc, "Muted")]', LookBy.XPATH)

    @property
    def direct_messages_tab(self):
        return Locators('//XCUIElementTypeOther[contains(@name, "Direct Messages")]',LookBy.XPATH) if self.is_ios else Locators('//android.view.View[contains(@content-desc, "Direct Messages")]', LookBy.XPATH)

    @property
    def gtok_tab(self):
        return Locators('//XCUIElementTypeStaticText[contains(@name, "GTok")]',LookBy.XPATH) if self.is_ios else Locators('//android.view.View[contains(@content-desc, "GTok")]', LookBy.XPATH)

    @property
    def direct_messages_privacy(self):
        return Locators('Privacy', LookBy.ACCESSIBILITY_ID) if self.is_ios else Locators('Privacy',LookBy.ACCESSIBILITY_ID)

    @property
    def allow_messages_from(self):
        return Locators("Allow messages from", LookBy.ACCESSIBILITY_ID)

    @property
    def people_you_follow(self):
        return Locators("People you follow", LookBy.ACCESSIBILITY_ID)

    @property
    def verified_accounts(self):
        return Locators("Verified accounts", LookBy.ACCESSIBILITY_ID)

    @property
    def from_everyone(self):
        return Locators("Everyone", LookBy.ACCESSIBILITY_ID) if self.is_ios else Locators("Everyone",LookBy.ACCESSIBILITY_ID)

    @property
    def manage_who_can_message_you(self):
        return Locators("Manage who can message you directly.", LookBy.ACCESSIBILITY_ID)

    @property
    def blocked_tab(self):
        return Locators('//XCUIElementTypeStaticText[contains(@name, "Blocked")]',LookBy.XPATH) if self.is_ios else Locators('//android.view.View[contains(@content-desc, "Blocked")]', LookBy.XPATH)

    @property
    def muted_tab(self):
        return Locators('//XCUIElementTypeOther[contains(@name, "Muted")]', LookBy.XPATH) if self.is_ios else Locators('//android.view.View[contains(@content-desc, "Muted")]', LookBy.XPATH)

    @property
    def media_quality_tab(self):
        return Locators('(//XCUIElementTypeOther[contains(@name, "Media Quality")])[2]',LookBy.XPATH) if self.is_ios else Locators('(//android.view.View[contains(@content-desc, "Media Quality")])[2]', LookBy.XPATH)

    @property
    def display_tab(self):
        return Locators('(//XCUIElementTypeOther[contains(@name, "Display")])[1]',LookBy.XPATH) if self.is_ios else Locators('(//android.view.View[contains(@content-desc, "Display")])[1]', LookBy.XPATH)

    @property
    def languages_tab(self):
        return Locators('(//XCUIElementTypeOther[contains(@name, "Languages")])[1]',LookBy.XPATH) if self.is_ios else Locators('(//android.view.View[contains(@content-desc, "Languages")])[1]', LookBy.XPATH)

    @property
    def media_storage_tab(self):
        return Locators('//XCUIElementTypeImage[contains(@name, "Media Storage")]',LookBy.XPATH) if self.is_ios else Locators('//android.widget.ImageView[contains(@content-desc, "Media Storage")]', LookBy.XPATH)

    @property
    def high_quality_media_tab(self):
        return Locators('//XCUIElementTypeImage[contains(@name, "High-quality Media")]',LookBy.XPATH) if self.is_ios else Locators('//android.widget.ImageView[contains(@content-desc, "High-quality Media")]', LookBy.XPATH)

    @property
    def video_autoplay_tab(self):
        return Locators('//XCUIElementTypeImage[contains(@name, "Video autoplay")]',LookBy.XPATH) if self.is_ios else Locators('//android.widget.ImageView[contains(@content-desc, "Video autoplay")]', LookBy.XPATH)
