from tests.mobile_app.pages.base_page import BasePage
from tests.mobile_app.pages.side_bar_menu_page import SideBarMenu
from tests.mobile_app.utils.locators import Locators
from tests.mobile_app.utils.look_up import LookBy


class DarkMode(SideBarMenu):
    @property
    def dark_mode_heading(self):
        return Locators('//XCUIElementTypeOther[contains(@name, "Dark Mode")]', LookBy.XPATH) if self.is_ios else Locators('//android.view.View[contains(@content-desc, "Dark Mode")]', LookBy.XPATH)
    @property
    def dark_mode(self):
        return Locators("Dark mode", LookBy.ACCESSIBILITY_ID) if self.is_ios else Locators("Dark mode",LookBy.ACCESSIBILITY_ID)

    @property
    def dark_mode_toggle(self):
        return Locators("**/XCUIElementTypeWindow[1]/XCUIElementTypeOther/XCUIElementTypeOther/XCUIElementTypeOther/XCUIElementTypeOther/XCUIElementTypeOther/XCUIElementTypeOther/XCUIElementTypeOther/XCUIElementTypeOther[2]/XCUIElementTypeOther[2]/XCUIElementTypeOther[2]/XCUIElementTypeOther[2]/XCUIElementTypeOther[2]/XCUIElementTypeOther[3]", LookBy.IOS_CLASS_CHAIN) if self.is_ios else Locators('new UiSelector().className("android.view.View").instance(9)',LookBy.ANDROID_UIAUTOMATOR)

    @property
    def use_device_setting(self):
        return Locators("Use device settings", LookBy.ACCESSIBILITY_ID) if self.is_ios else Locators("Use device settings",LookBy.ACCESSIBILITY_ID)