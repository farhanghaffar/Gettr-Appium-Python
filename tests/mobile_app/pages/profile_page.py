from tests.mobile_app.pages.settings import Settings
from tests.mobile_app.pages.side_bar_menu_page import SideBarMenu
from tests.mobile_app.utils.locators import Locators
from tests.mobile_app.utils.look_up import LookBy
from tests.mobile_app.utils.timers import TimeOut


class ProfilePage(SideBarMenu):
    @property
    def back_navigation_button(self):
        return Locators('**/XCUIElementTypeButton[8]', LookBy.IOS_CLASS_CHAIN) if self.is_ios else Locators(
            'go back',
            LookBy.ACCESSIBILITY_ID
        )

    def fetch_post_popup_text(self, platform, locator):
        if platform == "android":
            text = self.get_element_text_by_attribute(locator, "content-desc")
        else:
            text = self.get_element_text(locator)

        self.wait_until_invisible_with_retry(locator)
        return text

    @property
    def switch_profile_icon(self):
        return Locators("(//XCUIElementTypeImage)[2]", LookBy.XPATH) if self.is_ios else Locators(
            "//*[contains(@content-desc,'@')]/following-sibling::android.widget.ImageView[1]",
            LookBy.XPATH)

    @property
    def add_an_existing_account(self):
        return Locators('Add an existing account', LookBy.ACCESSIBILITY_ID) if self.is_ios else Locators(
            'Add an existing account',
            LookBy.ACCESSIBILITY_ID)

    @property
    def accounts(self):
        return Locators('Accounts', LookBy.ACCESSIBILITY_ID) if self.is_ios else Locators(
            '//android.view.View[@content-desc="Accounts"]',
            LookBy.XPATH)

    @property
    def edit(self):
        return Locators('Edit', LookBy.ACCESSIBILITY_ID) if self.is_ios else Locators(
            '//android.view.View[@content-desc="Edit"]',
            LookBy.XPATH)

    @property
    def create_a_new_account(self):
        return Locators('Create a new account', LookBy.ACCESSIBILITY_ID) if self.is_ios else Locators(
            'Create a new account',
            LookBy.ACCESSIBILITY_ID)

    @property
    def search_in_user_profile_icon(self):
        return Locators("search in user's profile", LookBy.ACCESSIBILITY_ID) if self.is_ios else Locators(
            "search in user's profile",
            LookBy.ACCESSIBILITY_ID,
        )

    @property
    def share_user_profile_icon(self):
        return Locators("Share User Profile", LookBy.ACCESSIBILITY_ID) if self.is_ios else Locators(
            "Share User Profile",
            LookBy.ACCESSIBILITY_ID,
        )

    @property
    def followers_label(self):
        return Locators(
            '//XCUIElementTypeStaticText[contains(@name,"Followers")]',
            LookBy.XPATH
        ) if self.is_ios else Locators(
            '//android.view.View[contains(@content-desc,"Followers")]',
            LookBy.XPATH
        )

    @property
    def posts_tab(self):
        return Locators(
            "//XCUIElementTypeOther[contains(@name, 'Posts')]",
            LookBy.XPATH
        ) if self.is_ios else Locators(
            "//android.view.View[contains(@content-desc, 'Posts')]",
            LookBy.XPATH
        )

    @property
    def replies_tab(self):
        return Locators(
            "//XCUIElementTypeStaticText[contains(@name, 'Replies')]",
            LookBy.XPATH
        ) if self.is_ios else Locators(
            "//android.view.View[contains(@content-desc, 'Replies')]",
            LookBy.XPATH
        )

    @property
    def live_tab(self):
        return Locators(
            "//XCUIElementTypeStaticText[contains(@name, 'Live')]",
            LookBy.XPATH
        ) if self.is_ios else Locators(
            "//android.view.View[contains(@content-desc, 'Live')]",
            LookBy.XPATH
        )

    @property
    def gtok_tab(self):
        return Locators(
            "//XCUIElementTypeStaticText[contains(@name, 'GTok')]",
            LookBy.XPATH
        ) if self.is_ios else Locators(
            "//android.view.View[contains(@content-desc, 'GTok')]",
            LookBy.XPATH
        )

    @property
    def following_label(self):
        return Locators(
            '//XCUIElementTypeStaticText[contains(@name,"Following")]',
            LookBy.XPATH
        ) if self.is_ios else Locators(
            '//android.view.View[contains(@content-desc,"Following")]',
            LookBy.XPATH
        )

    @property
    def edit_profile(self):
        return Locators("Edit Profile", LookBy.ACCESSIBILITY_ID) if self.is_ios else Locators(
            "Edit Profile",
            LookBy.ACCESSIBILITY_ID,
        )

    def get_profile_text(self, username, platform):
        if platform == "android":
            return self.get_element_text_by_attribute(
                self.get_username_profile_label(username), "content-desc"
            )
        else:
            return self.get_element_text_by_attribute(
                self.get_username_profile_label(username), "label"
            )

    def get_username_profile_label(self, username):
        return Locators(
            f'//XCUIElementTypeStaticText[contains(@name, "{username}")]',
            LookBy.XPATH,
            time_out=TimeOut.THREE_SECONDS,
        ) if self.is_ios else Locators(
            f'//*[contains(@content-desc, "{username}")]',
            LookBy.XPATH,
            time_out=TimeOut.THREE_SECONDS,
        )

    def profile_info_texts_by_index(self,index: int):
        return (
            Locators(f"(//XCUIElementTypeStaticText)[{index}]", LookBy.XPATH)
            if self.is_ios
            else Locators(f"(//android.widget.ScrollView//android.view.View[@content-desc])[{index}]", LookBy.XPATH)
        )

    def profile_input_fields_by_index(self, index: int):
        return (
            Locators(f"(//XCUIElementTypeTextField)[{index}]", LookBy.XPATH)
            if self.is_ios
            else Locators(f"(//android.widget.EditText)[{index}]", LookBy.XPATH)
        )

    @property
    def save_profile(self):
        return Locators('Save', LookBy.ACCESSIBILITY_ID) if self.is_ios else Locators(
            'Save',
            LookBy.ACCESSIBILITY_ID)

    @property
    def profile_saved(self):
        return Locators(
            '//XCUIElementTypeImage[contains(@name, "Your profile was saved.")]',
            LookBy.XPATH,
            time_out=TimeOut.THREE_SECONDS,
        ) if self.is_ios else Locators(
            '//android.widget.ImageView[contains(@content-desc, "Your profile was saved.")]',
            LookBy.XPATH,
            time_out=TimeOut.THREE_SECONDS,
        )
