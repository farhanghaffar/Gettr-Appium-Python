from tests.mobile_app.pages.base_page import BasePage
from tests.mobile_app.utils.locators import Locators
from tests.mobile_app.utils.look_up import LookBy
from tests.mobile_app.utils.timers import TimeOut


class Settings(BasePage):

    @property
    def settings_heading(self):
        return Locators('//XCUIElementTypeOther[contains(@name, "Settings")]',LookBy.XPATH) if self.is_ios else Locators('//android.view.View[contains(@content-desc, "Settings")]', LookBy.XPATH)

    @property
    def account_tab(self):
        return Locators('(//XCUIElementTypeOther[contains(@name, "Account")])[1]',LookBy.XPATH) if self.is_ios else Locators('(//android.view.View[contains(@content-desc, "Account")])[1]',LookBy.XPATH)

    @property
    def content_privacy_tab(self):
        return Locators('(//XCUIElementTypeOther[contains(@name, "Content & Privacy")])[1]',LookBy.XPATH) if self.is_ios else Locators('(//android.view.View[contains(@content-desc, "Content & Privacy")])[1]', LookBy.XPATH)


    @property
    def security_and_account_access_tab(self):
        return Locators('(//XCUIElementTypeOther[contains(@name, "Security & Account")])[1]',LookBy.XPATH) if self.is_ios else Locators('(//android.view.View[contains(@content-desc, "Security & Account")])[1]', LookBy.XPATH)

    @property
    def notification_tab(self):
        return Locators('(//XCUIElementTypeOther[contains(@name, "Notification")])[1]',LookBy.XPATH) if self.is_ios else Locators('(//android.view.View[contains(@content-desc, "Notification")])[1]', LookBy.XPATH)

    @property
    def display_languages_tab(self):
        return Locators('(//XCUIElementTypeOther[contains(@name, "Display, Languages")])[1]',LookBy.XPATH) if self.is_ios else Locators('(//android.view.View[contains(@content-desc, "Display, Languages")])[1]', LookBy.XPATH)

    @property
    def account_tab(self):
        return Locators('(//XCUIElementTypeOther[contains(@name, "Account")])[1]',LookBy.XPATH) if self.is_ios else Locators('(//android.view.View[contains(@content-desc, "Account")])[1]', LookBy.XPATH)
