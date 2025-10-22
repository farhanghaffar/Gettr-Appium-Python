from tests.mobile_app.pages.base_page import BasePage
from tests.mobile_app.utils.locators import Locators
from tests.mobile_app.utils.look_up import LookBy


class Messages(BasePage):
    @property
    def direct_messages_heading(self):
        return Locators("Direct Messages", LookBy.ACCESSIBILITY_ID) if self.is_ios else Locators("Direct Messages", LookBy.ACCESSIBILITY_ID)
    @property
    def start_chatting(self):
        return Locators("Let’s start chatting!", LookBy.ACCESSIBILITY_ID) if self.is_ios else Locators("Let’s start chatting!", LookBy.ACCESSIBILITY_ID)
    @property
    def new_chat_heading(self):
        return Locators("New Chat", LookBy.ACCESSIBILITY_ID) if self.is_ios else Locators("New Chat", LookBy.ACCESSIBILITY_ID)
    @property
    def create_group(self):
        return Locators("Create a Group", LookBy.ACCESSIBILITY_ID) if self.is_ios else Locators("Create a Group",LookBy.ACCESSIBILITY_ID)
    @property
    def new_chat_icon(self):
        return Locators("//XCUIElementTypeImage[2]", LookBy.XPATH) if self.is_ios else Locators("//android.widget.ImageView[2]", LookBy.XPATH)
    @property
    def new_chat_go_back(self):
        return Locators("///XCUIElementTypeButton", LookBy.XPATH) if self.is_ios else Locators("//android.widget.ImageView[1]", LookBy.XPATH)
    @property
    def menu(self):
        return Locators("//XCUIElementTypeImage[3]", LookBy.XPATH) if self.is_ios else Locators("//android.widget.ImageView[3]", LookBy.XPATH)