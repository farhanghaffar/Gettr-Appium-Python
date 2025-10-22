from tests.mobile_app.pages.base_page import BasePage
from tests.mobile_app.utils.locators import Locators
from tests.mobile_app.utils.look_up import LookBy
from tests.mobile_app.utils.timers import TimeOut


class SideBarMenu(BasePage):

    @property
    def profile_icon(self):
        return Locators('side menu button', LookBy.ACCESSIBILITY_ID) if self.is_ios else Locators(
            'side menu button',
            LookBy.ACCESSIBILITY_ID)

    @property
    def profile_tab(self):
        return Locators('Profile', LookBy.ACCESSIBILITY_ID) if self.is_ios else Locators(
            'Profile',
            LookBy.ACCESSIBILITY_ID)

    @property
    def about_tab(self):
        return Locators('About', LookBy.ACCESSIBILITY_ID) if self.is_ios else Locators(
            'About',
            LookBy.ACCESSIBILITY_ID)

    @property
    def messages_tab(self):
        return Locators('Messages', LookBy.ACCESSIBILITY_ID) if self.is_ios else Locators(
            'Messages',
            LookBy.ACCESSIBILITY_ID)

    @property
    def bookmarks_tab(self):
        return Locators('Bookmarks', LookBy.ACCESSIBILITY_ID) if self.is_ios else Locators(
            'Bookmarks',
            LookBy.ACCESSIBILITY_ID)

    @property
    def downloads_tab(self):
        return Locators('Downloads', LookBy.ACCESSIBILITY_ID) if self.is_ios else Locators(
            'Downloads',
            LookBy.ACCESSIBILITY_ID)

    @property
    def analytics_tab(self):
        return Locators('Analytics', LookBy.ACCESSIBILITY_ID) if self.is_ios else Locators(
            '//android.view.View[contains(@content-desc,"Analytics")]',
            LookBy.XPATH)

    @property
    def help_feedback_tab(self):
        return Locators('Help & feedback', LookBy.ACCESSIBILITY_ID) if self.is_ios else Locators(
            'Help & feedback',
            LookBy.ACCESSIBILITY_ID)

    @property
    def dark_mode_tab(self):
        return Locators('Dark mode\nSystem', LookBy.ACCESSIBILITY_ID) if self.is_ios else Locators('Dark mode\nSystem',LookBy.ACCESSIBILITY_ID)

    @property
    def settings_tab(self):
        return Locators('Settings', LookBy.ACCESSIBILITY_ID) if self.is_ios else Locators(
            'Settings',
            LookBy.ACCESSIBILITY_ID)

    def switch_account(self, account_identifier: str):
        return Locators(
            f'//XCUIElementTypeOther[contains(@name,"{account_identifier}")]',LookBy.XPATH) if self.is_ios else Locators(
            f'//*[@text="{account_identifier}"]',
            LookBy.XPATH
        )

    def get_tab_texts(self, platform):
        if platform == "android":
            profile_tab_text = self.get_element_text_by_attribute(self.profile_tab, "content-desc")
            messages_tab_text = self.get_element_text_by_attribute(self.messages_tab, "content-desc")
            bookmarks_tab_text = self.get_element_text_by_attribute(self.bookmarks_tab, "content-desc")
            analytics_tab_text = self.get_element_text_by_attribute(self.analytics_tab, "content-desc")
            downloads_tab_text = self.get_element_text_by_attribute(self.downloads_tab, "content-desc")
            about_tab_text = self.get_element_text_by_attribute(self.about_tab, "content-desc")
            settings_tab_text = self.get_element_text_by_attribute(self.settings_tab, "content-desc")
        else:  # iOS
            profile_tab_text = self.get_element_text(self.profile_tab)
            messages_tab_text = self.get_element_text(self.messages_tab)
            bookmarks_tab_text = self.get_element_text(self.bookmarks_tab)
            analytics_tab_text = self.get_element_text(self.analytics_tab)
            downloads_tab_text = self.get_element_text(self.downloads_tab)
            about_tab_text = self.get_element_text(self.about_tab)
            settings_tab_text = self.get_element_text(self.settings_tab)

        return (
            profile_tab_text,
            messages_tab_text,
            bookmarks_tab_text,
            analytics_tab_text,
            downloads_tab_text,
            about_tab_text,
            settings_tab_text,
        )

    def get_username_text(self):
        """Get username text handling platform differences"""
        if self.is_ios:
            return self.get_element_text(self.get_username)
        else:  # Android
            return self.get_element_text_by_attribute(self.get_username, "content-desc")

    @property
    def get_username(self):
        return Locators("//*[contains(@name,'@')]",
                        LookBy.XPATH) if self.is_ios else Locators(
            "(//*[contains(@content-desc,'@')])[1]",
            LookBy.XPATH)

    def profile_image(self, name):
        return Locators(f"//*[contains(@name,'{name}')]/following-sibling::XCUIElementTypeOther",
                        LookBy.XPATH) if self.is_ios else Locators(
            "//android.view.View[contains(@content-desc,'@')]/android.widget.ImageView",
            LookBy.XPATH)

    def profile_no_image(self, name):
        return Locators(f"//*[contains(@name,'{name}')]/following-sibling::XCUIElementTypeImage",
                        LookBy.XPATH) if self.is_ios else Locators(
            "//android.view.View[contains(@content-desc,'@')]/android.widget.ImageView",
            LookBy.XPATH)

    def username(self, name):
        return Locators(f"//*[contains(@name, '{name}')]", LookBy.XPATH) if self.is_ios else Locators(
            "//*[contains(@content-desc,'@')][1]",
            LookBy.XPATH)

    @property
    def following_button(self):
        return Locators("//*[contains(@name, 'Following')]", LookBy.XPATH) if self.is_ios else Locators(
            "//*[contains(@content-desc, 'Following')]",
            LookBy.XPATH)

    @property
    def followers_button(self):
        return Locators("//*[contains(@name, 'Followers')]", LookBy.XPATH) if self.is_ios else Locators(
            "//*[contains(@content-desc, 'Followers')]",
            LookBy.XPATH)

    def selected_account(self, name):
        return Locators(f"//*[contains(@name, '{name}')]", LookBy.XPATH) if self.is_ios else Locators(
            f"//*[contains(@content-desc, '{name}')]",
            LookBy.XPATH)

    def switch_account_button_with_image(self, name):
        return Locators(f"//*[contains(@name, '{name}')]/following::XCUIElementTypeImage[1]",
                        LookBy.XPATH) if self.is_ios else Locators(
            "//*[contains(@content-desc,'@')][1]/following-sibling::android.widget.ImageView[1]",
            LookBy.XPATH)

    def switch_account_button_without_image(self, name):
        return Locators(f"//*[contains(@name, '{name}')]/following::XCUIElementTypeImage[2]",
                        LookBy.XPATH) if self.is_ios else Locators(
            "//*[contains(@content-desc,'@')][1]/following-sibling::android.widget.ImageView[2]",
            LookBy.XPATH)

    def get_switch_account_button(self, name):
        found_image = False

        try:
            self.get_element(self.profile_image(name))
            found_image = True
        except:
            self.get_element(self.profile_no_image(name))

        if found_image:
            return self.get_element(self.switch_account_button_with_image(name))
        else:
            return self.get_element(self.switch_account_button_without_image(name))

    def validate_profile_image(self, user_name):
        """
        Validate that either a profile image or a placeholder is visible for the given user.
        If both fail, the test will fail with detailed error messages.
        """
        try:
            profile_image = self.get_element(self.profile_image(user_name))
            assert profile_image.is_displayed(), "❌ Profile image is not visible"
            return
        except:
            profile_no_image = self.get_element(self.profile_no_image(user_name))
            assert profile_no_image.is_displayed(), "❌ No-profile image placeholder is not visible"
            return