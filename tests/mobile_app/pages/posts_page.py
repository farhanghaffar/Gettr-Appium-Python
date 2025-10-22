from tests.mobile_app.pages.base_page import BasePage
from tests.mobile_app.utils.locators import Locators
from tests.mobile_app.utils.look_up import LookBy


class Posts(BasePage):

    def latest_post(self, message):
        return Locators(f"{message}", LookBy.ACCESSIBILITY_ID) if self.is_ios else Locators( f'//android.view.View[@content-desc="{message}"]', LookBy.XPATH)

    def latest_updated_post(self, message):
        return Locators(f'name == "{message} (Edited)"', LookBy.IOS_PREDICATE) if self.is_ios else Locators(f'(//android.view.View[@content-desc="{message} (Edited)"])[1]',LookBy.XPATH)

    def latest_video_post(self, date_text):
        return (Locators(f'//XCUIElementTypeStaticText[@name="{date_text}"]',LookBy.XPATH)if self.is_ios else Locators( f"//android.view.View[@content-desc='{date_text}']", LookBy.XPATH))

    def edit_post_locator(self, message):
        return Locators("//XCUIElementTypeTextField", LookBy.XPATH) if self.is_ios else Locators(f'//android.widget.EditText[@text="{message}"]',LookBy.XPATH)


    @property
    def menu(self):
        return Locators('(//XCUIElementTypeOther[@name="context menu"])[1]', LookBy.XPATH) if self.is_ios else Locators('(//android.view.View[@content-desc="context menu"])[1]',LookBy.XPATH)

    @property
    def delete_post(self):
        return Locators('Delete', LookBy.ACCESSIBILITY_ID) if self.is_ios else Locators('//android.widget.ImageView[@content-desc="Delete"]',LookBy.XPATH)

    @property
    def edit_post(self):
        return Locators('Edit post', LookBy.ACCESSIBILITY_ID) if self.is_ios else Locators('Edit post',LookBy.ACCESSIBILITY_ID)

    @property
    def edit_post_field(self):
        return Locators('', LookBy.ACCESSIBILITY_ID) if self.is_ios else Locators('(//android.widget.EditText)[2]',LookBy.XPATH)

    @property
    def save_post(self):
        return Locators('Save', LookBy.ACCESSIBILITY_ID) if self.is_ios else Locators('Save',LookBy.ACCESSIBILITY_ID)

    @property
    def confirm_delete(self):
        return Locators('Delete', LookBy.ACCESSIBILITY_ID) if self.is_ios else Locators('//android.view.View[@content-desc="Delete"]',LookBy.XPATH)

    @property
    def video_menu(self):
        return Locators('vision options', LookBy.ACCESSIBILITY_ID) if self.is_ios else Locators('//android.widget.Button[@content-desc="vision options"]',LookBy.XPATH)

    @property
    def delete_video(self):
        return Locators('Delete', LookBy.ACCESSIBILITY_ID) if self.is_ios else Locators('Delete', LookBy.ACCESSIBILITY_ID)

    @property
    def confirm_delete_video(self):
        return Locators('Delete', LookBy.ACCESSIBILITY_ID) if self.is_ios else Locators( 'Delete', LookBy.ACCESSIBILITY_ID)

    @property
    def deleted_post(self):
        return Locators('Deleted successfully', LookBy.ACCESSIBILITY_ID) if self.is_ios else Locators('//android.widget.ImageView[@content-desc="Deleted successfully"]', LookBy.XPATH)

    @property
    def saved_post(self):
        return Locators('Your post was saved', LookBy.ACCESSIBILITY_ID) if self.is_ios else Locators('//android.widget.ImageView[@content-desc="Your post was saved"]',LookBy.XPATH)


    def get_latest_post(self, post_locator, platform):
        if platform == "android":
            return self.get_element_text_by_attribute(post_locator, "content-desc")
        else:
            return self.get_element_text_by_attribute(post_locator, "value")
