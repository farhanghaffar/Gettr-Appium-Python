from tests.mobile_app.pages.home_page import HomePage
from tests.mobile_app.utils.attempts import Attempts
from tests.mobile_app.utils.locators import Locators
from tests.mobile_app.utils.look_up import LookBy
from tests.mobile_app.utils.timers import TimeOut


class VisionPage(HomePage):

    @property
    def vision_explore_tab(self):
        """Explore tab on vision page"""
        return Locators('Explore', LookBy.ACCESSIBILITY_ID) if self.is_ios else Locators(
            '//android.view.View[@content-desc="Explore"]',
            LookBy.XPATH)

    @property
    def vision_following_tab(self):
        """Following tab on vision page"""
        return Locators('Following', LookBy.ACCESSIBILITY_ID) if self.is_ios else Locators(
            '//android.view.View[@content-desc="Following"]',
            LookBy.XPATH)

    @property
    def vision_camera_icon(self):
        return Locators("**/XCUIElementTypeWindow[1]/XCUIElementTypeOther/XCUIElementTypeOther/XCUIElementTypeOther/XCUIElementTypeOther/XCUIElementTypeOther/XCUIElementTypeOther/XCUIElementTypeOther/XCUIElementTypeOther[2]/XCUIElementTypeOther[2]/XCUIElementTypeOther[2]/XCUIElementTypeOther[2]/XCUIElementTypeOther[2]/XCUIElementTypeImage",LookBy.IOS_CLASS_CHAIN)

    @property
    def vision_like_button(self):
        """Vision Like button"""
        return Locators('//XCUIElementTypeButton[contains(@name, "like")]', LookBy.XPATH) if self.is_ios else Locators(
            '//android.widget.Button[contains(@content-desc, "like")]', LookBy.XPATH)

    @property
    def vision_comment_button(self):
        """Vision Comment button"""
        return Locators('//XCUIElementTypeButton[contains(@name, "Comment")]',LookBy.XPATH) if self.is_ios else Locators(
            '//android.widget.Button[contains(@content-desc, "Comment")]', LookBy.XPATH)

    @property
    def vision_repost_button(self):
        """Vision Repost button"""
        return Locators('//XCUIElementTypeButton[contains(@name, "repost")]',LookBy.XPATH) if self.is_ios else Locators(
            '//android.widget.Button[contains(@content-desc, "repost")]', LookBy.XPATH)

    @property
    def vision_tip_button(self):
        """Vision Tip button"""
        return Locators('//XCUIElementTypeButton[contains(@name, "tip")]', LookBy.XPATH) if self.is_ios else Locators('//android.widget.Button[contains(@content-desc, "tip")]', LookBy.XPATH)

    @property
    def vision_save_button(self):
        """Vision Share button"""
        return Locators('(//XCUIElementTypeButton[contains(@name, "share")])[1]', LookBy.XPATH) if self.is_ios else Locators(
            '//android.widget.Button[contains(@content-desc, "share")]', LookBy.XPATH)

    @property
    def vision_share_button(self):
        """Share button (3rd occurrence)"""
        return Locators('(//XCUIElementTypeButton[contains(@name, "share")])[2]',LookBy.XPATH) if self.is_ios else Locators(
            '(//android.widget.Button[contains(@content-desc, "share")])[2]', LookBy.XPATH)

    @property
    def vision_options_button(self):
        """Vision options button"""
        return Locators('//XCUIElementTypeButton[contains(@name, "vision options")]',LookBy.XPATH) if self.is_ios else Locators(
            '//android.widget.Button[contains(@content-desc, "vision options")]', LookBy.XPATH)

    @property
    def follow_button(self):
        """Follow/Following button on vision page"""
        if self.is_ios:
            # Match either "Follow" or "Following"
            return Locators(
                '(//XCUIElementTypeStaticText[@name="Follow"] | //XCUIElementTypeStaticText[@name="Following"])[1]',
                LookBy.XPATH
            )
        else:
            # Android: still just "Follow"
            return Locators(
                '//android.view.View[@content-desc="Follow"]',
                LookBy.XPATH
            )

    def validate_vision_page_buttons(self):
        """
        Validate all key buttons and images on Vision page.
        """
        self.logger.info("=" * 70)
        self.logger.info("✨ Starting Vision page buttons and elements validation...")

        # Validate buttons
        buttons = {
            "Comment": self.vision_comment_button,
            "Like": self.vision_like_button,
            "Repost": self.vision_repost_button,
            "Tip": self.vision_tip_button,
            "Save": self.vision_save_button,
            "Options": self.vision_options_button,
            "Share": self.vision_share_button,
        }

        for name, locator in buttons.items():
            element = self.get_element(locator)
            assert element.is_displayed(), f"❌ {name} button not visible on Vision page"
            self.logger.info(f"✅ {name} button visible")
        self.logger.info("✅ Vision page buttons validation completed successfully")
        self.logger.info("=" * 70)
        return True

    def _validate_vision_page_ui_navigation(self):
        """
        Validate Vision page navigation, tabs, and key elements.
        """
        self.logger.info("\n" + "=" * 70)
        self.logger.info("✨Starting Vision page navigation validation...")

        # Click Vision button
        vision_btn = self.get_element(self.vision_button)
        assert vision_btn.is_displayed(), "❌ Vision button not found"
        vision_btn.click()
        self.logger.info("✅ Clicked Vision button")

        # Wait for page to load
        self.wait_for_content_to_load(TimeOut.TWO_SECONDS)
        self.logger.info("⏳ Waiting for Vision page content to load...")

        # Validate Explore tab
        self.wait_until_visible_with_retry(self.follow_button, Attempts.TEN)
        explore_tab = self.get_element(self.vision_explore_tab)
        assert explore_tab.is_displayed(), "❌ Explore tab not found on Vision page"
        self.logger.info("🏷️ Explore tab found on Vision page")

        # Validate Following tab
        following_tab = self.get_element(self.vision_following_tab)
        assert following_tab.is_displayed(), "❌ Following tab not found on Vision page"
        self.logger.info("🏷️ Following tab found on Vision page")

        # validate camera icon
        camera_icon = self.get_element(self.vision_camera_icon)
        assert camera_icon.is_displayed(), "❌ vision button not found on Vision page"
        self.logger.info("🔗 vision button found on Vision page")

        # Validate Follow button
        follow_btn = self.get_element(self.follow_button)
        assert follow_btn.is_displayed(), "❌ Follow button not found on Vision page"
        self.logger.info("➕ Follow button found on Vision page")

        self.logger.info("✅ Vision page navigation validation completed successfully")
        self.logger.info("=" * 70)

    def validate_vision_page_navigation(self):
        """
        Validate vision button navigation and elements
        """
        self.logger.info("👁 Starting vision page navigation validation...")

        # Click vision button
        vision_btn = self.get_element(self.vision_button)
        assert vision_btn.is_displayed(), "Vision button not found"
        vision_btn.click()
        self.logger.info("✓ Clicked vision button")

        # Wait for page to load
        self.wait_for_content_to_load(TimeOut.THREE_SECONDS)

        # Validate Explore tab
        self.wait_until_visible_with_retry(self.follow_button, Attempts.TEN)
        explore_tab = self.get_element(self.vision_explore_tab)
        assert explore_tab.is_displayed(), "Explore tab not found on vision page"
        self.logger.info("✓ Explore tab found on vision page")

        # Validate Following tab
        following_tab = self.get_element(self.vision_following_tab)
        assert following_tab.is_displayed(), "Following tab not found on vision page"
        self.logger.info("✓ Following tab found on vision page")

        # Validate Share button
        share_btn = self.get_element(self.vision_share_button)
        assert share_btn.is_displayed(), "Share button not found on vision page"
        self.logger.info("✓ Share button found on vision page")

        # Validate Follow button
        follow_btn = self.get_element(self.follow_button)
        assert follow_btn.is_displayed(), "Follow button not found on vision page"
        self.logger.info("✓ Follow button found on vision page")

        self.logger.info("✅ Vision page navigation validation completed")
        return True

    def validate_vision_options_menu(self):
        """
        Validate the Vision page 3-dot options menu:
        - Check visibility of the options button
        - Click it
        - Validate all menu options
        - Close menu via Cancel button
        """
        self.logger.info("=" * 70)
        self.logger.info("✨ Starting Vision page 3-dot options menu validation...")

        # Step 1: Check visibility of 3-dot options button
        options_btn = self.get_element(self.vision_options_button)
        assert options_btn.is_displayed(), "❌ Vision options (3-dot) button not visible"
        self.logger.info("✅ Vision options (3-dot) button visible")

        # Step 2: Click the 3-dot button
        options_btn.click()
        self.logger.info("▶ Clicked Vision 3-dot options button")
        self.wait_for_content_to_load(TimeOut.ONE_SECOND)

        # Step 3: Validate each option
        options_validated = 0
        option_elements = {
            "Follow/Unfollow": self.follow_unfollow_option,
            "Mute": self._mute_option,
            "Block": self._block_option,
            "Not Interested": self._not_interested_option,
            "Report": self._following_report_option,
            "Download": self.download_option
        }

        for name, locator in option_elements.items():
            element = self.get_element(locator)
            assert element.is_displayed(), f"❌ {name} option not displayed in Vision menu"
            self.logger.info(f"✅ {name} option displayed")
            options_validated += 1

        cancel_btn = self.get_element(self.cancel_button)
        assert cancel_btn.is_displayed(), "❌ Cancel option not displayed"
        self.logger.info("✅ Cancel option displayed")
        options_validated += 1

        cancel_btn.click()
        self.wait_for_content_to_load(TimeOut.TWO_SECONDS)
        self.logger.info("🛑 Vision 3-dot options menu closed")

        self.logger.info(f"✅ Total options validated: {options_validated}")
        self.logger.info("✨ Vision page options menu validation completed successfully")
        self.logger.info("=" * 70)
        return True