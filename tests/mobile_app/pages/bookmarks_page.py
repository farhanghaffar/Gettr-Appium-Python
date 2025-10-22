from tests.mobile_app.pages.base_page import BasePage
from tests.mobile_app.pages.messages_page import Messages
from tests.mobile_app.utils.locators import Locators
from tests.mobile_app.utils.look_up import LookBy


class BookMarks(Messages):
    @property
    def bookmarks_heading(self):
        return Locators("Bookmarks",LookBy.ACCESSIBILITY_ID) if self.is_ios else Locators("Bookmarks",LookBy.ACCESSIBILITY_ID)
    @property
    def bookmarks_posts(self):
        return Locators("**/XCUIElementTypeWindow[1]/XCUIElementTypeOther/XCUIElementTypeOther/XCUIElementTypeOther/XCUIElementTypeOther/XCUIElementTypeOther/XCUIElementTypeOther/XCUIElementTypeOther/XCUIElementTypeOther[2]/XCUIElementTypeOther[2]/XCUIElementTypeOther[2]/XCUIElementTypeOther[2]/XCUIElementTypeOther[2]/XCUIElementTypeOther[3]/XCUIElementTypeOther[2]/XCUIElementTypeOther[1]", LookBy.IOS_CLASS_CHAIN) if self.is_ios else Locators('new UiSelector().className("android.view.View").instance(9)',LookBy.ANDROID_UIAUTOMATOR)
    @property
    def no_bookmarks(self):
        return Locators("You haven't bookmarked anything yet", LookBy.ACCESSIBILITY_ID) if self.is_ios else Locators("You haven't bookmarked anything yet",LookBy.ACCESSIBILITY_ID)


