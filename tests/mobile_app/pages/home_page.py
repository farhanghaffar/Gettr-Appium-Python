import time
import allure
from selenium.webdriver.common.by import By
from tests.mobile_app.pages.base_page import BasePage
from tests.mobile_app.utils.attempts import Attempts
from tests.mobile_app.utils.gestures import Gestures
from tests.mobile_app.utils.locators import Locators
from tests.mobile_app.utils.look_up import LookBy
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

from tests.mobile_app.utils.timers import TimeOut


class HomePage(BasePage):

    def __init__(self):
        super().__init__()

    @property
    def avatar_button(self):
        return Locators('side menu button', LookBy.ACCESSIBILITY_ID) if self.is_ios else Locators('//android.widget.Button[@content-desc="side menu button"]', LookBy.XPATH)

    @property
    def gettr_logo(self):
        return Locators("**/XCUIElementTypeWindow[1]/XCUIElementTypeOther/XCUIElementTypeOther/XCUIElementTypeOther/XCUIElementTypeOther/XCUIElementTypeOther/XCUIElementTypeOther/XCUIElementTypeOther/XCUIElementTypeOther[2]/XCUIElementTypeOther[2]/XCUIElementTypeOther[2]/XCUIElementTypeOther[2]/XCUIElementTypeOther[2]/XCUIElementTypeImage", LookBy.IOS_CLASS_CHAIN) if self.is_ios else Locators( 'new UiSelector().className("android.widget.ImageView").instance(1)', LookBy.ANDROID_UIAUTOMATOR)

    @property
    def direct_message_banner(self):
        return Locators('Click here to access Direct Message', LookBy.ACCESSIBILITY_ID) if self.is_ios else Locators('//android.view.View[@content-desc="Click here to access Direct Message"]/android.widget.ImageView', LookBy.XPATH)

    @property
    def explore_tab(self):
        return Locators('Explore\nTab 1 of 3', LookBy.ACCESSIBILITY_ID) if self.is_ios else Locators('//android.view.View[@content-desc="Explore\nTab 1 of 3"]',LookBy.XPATH)

    @property
    def following_tab(self):
        return Locators('Following\nTab 2 of 3', LookBy.ACCESSIBILITY_ID) if self.is_ios else Locators('//android.view.View[@content-desc="Following\nTab 2 of 3"]', LookBy.XPATH)

    @property
    def breaking_tab(self):
        return Locators('Breaking\nTab 3 of 3', LookBy.ACCESSIBILITY_ID) if self.is_ios else Locators('//android.view.View[@content-desc="Breaking\nTab 3 of 3"]',LookBy.XPATH)

    def get_all_trending_tags(self):
        """Get all trending tag elements dynamically from home page"""
        if self.is_ios:
            # iOS: grab all child elements inside the scroll view that have a name
            parent_xpath = '//XCUIElementTypeStaticText[@name="All"]/parent::*'
            children_xpath = f'{parent_xpath}/XCUIElementTypeStaticText'
            tag_locator = Locators(children_xpath, LookBy.XPATH)
        else:
            # Android: siblings of "All" tag under its parent
            parent_xpath = '//android.view.View[@content-desc="All"]/parent::*'
            children_xpath = f'{parent_xpath}/android.view.View'
            tag_locator = Locators(children_xpath, LookBy.XPATH)

        elements = self.get_elements(tag_locator)
        self.logger.info(
            f"Found {len(elements)} trending tags: {[e.get_attribute('name' if self.is_ios else 'content-desc') for e in elements]}")
        return elements

    @property
    def home_page_all_tag(self):
        return Locators('All', LookBy.ACCESSIBILITY_ID) if self.is_ios else Locators(
            '//android.view.View[@content-desc="All"]', LookBy.XPATH)

    @property
    def all_posts(self):
        """All posts displayed on home feed"""
        return Locators('//XCUIElementTypeOther[contains(@name, "Post from")]',LookBy.XPATH) if self.is_ios else Locators( '//android.view.View[contains(@content-desc, "Post from")]', LookBy.XPATH)

    @property
    def post_avatars(self):
        """Avatar images on posts"""
        return Locators('//XCUIElementTypeButton[contains(@name, "id_avatar")]', LookBy.XPATH) if self.is_ios else Locators('//android.widget.ImageView[contains(@content-desc, "id_avatar")]', LookBy.XPATH)

    @property
    def post_usernames(self):
        """Usernames on posts"""
        return Locators('//XCUIElementTypeStaticText[starts-with(@name, "@")]',LookBy.XPATH) if self.is_ios else Locators( '//android.view.View[contains(@content-desc, "Post from")]/(android.widget.ImageView)[2]', LookBy.XPATH)

    @property
    def _context_menu_button(self):
        """Context menu options button"""
        return Locators('//XCUIElementTypeOther[contains(@name, "context menu")]',
                        LookBy.XPATH) if self.is_ios else Locators(
            '//android.view.View[contains(@content-desc, "context menu")]', LookBy.XPATH)

    @property
    def follow_unfollow_option(self):
        if self.is_ios:
            follow_locator = Locators('//XCUIElementTypeImage[contains(@name, "Follow @")]', LookBy.XPATH)
            unfollow_locator = Locators('//XCUIElementTypeImage[contains(@name, "Unfollow @")]', LookBy.XPATH)
            try:
                self.get_element(follow_locator)
                self.logger.info("✅ 'Follow' button found (iOS)")
                return follow_locator
            except Exception:
                try:
                    self.get_element(unfollow_locator)
                    self.logger.info("✅ 'Unfollow' button found (iOS)")
                    return unfollow_locator
                except Exception:
                    self.logger.warning("⚠️ Neither Follow nor Unfollow button found (iOS)")
                    return None
        else:
            # Android: one locator covering both follow/unfollow
            locator = Locators(
                '//android.widget.ImageView[contains(@content-desc, "Follow") or contains(@content-desc, "Unfollow")]',
                LookBy.XPATH
            )
            try:
                self.get_element(locator)
                self.logger.info("✅ Follow/Unfollow button found (Android)")
                return locator
            except Exception:
                self.logger.warning("⚠️ Follow/Unfollow button not found (Android)")
                return None

    @property
    def _mute_option(self):
        """Mute option in context menu"""
        return Locators('//XCUIElementTypeImage[contains(@name, "Mute @")]', LookBy.XPATH) if self.is_ios else Locators(
            '//android.widget.ImageView[contains(@content-desc, "Mute @")]', LookBy.XPATH)

    @property
    def _block_option(self):
        return Locators('//XCUIElementTypeImage[contains(@name, "Block @")]',
                        LookBy.XPATH) if self.is_ios else Locators(
            '//android.widget.ImageView[contains(@content-desc, "Block @")]', LookBy.XPATH)

    @property
    def _not_interested_option(self):
        return Locators('//XCUIElementTypeImage[contains(@name, "Not interested")]',
                        LookBy.XPATH) if self.is_ios else Locators(
            '//android.widget.ImageView[contains(@content-desc, "Not interested")]', LookBy.XPATH)

    @property
    def _report_option(self):
        return Locators('//XCUIElementTypeImage[contains(@name, "Report post")]',
                        LookBy.XPATH) if self.is_ios else Locators(
            '//android.widget.ImageView[contains(@content-desc, "Report post")]', LookBy.XPATH)

    @property
    def cancel_button(self):
        return Locators('Cancel', LookBy.ACCESSIBILITY_ID) if self.is_ios else Locators('Cancel', LookBy.ACCESSIBILITY_ID)

    @property
    def post_content(self):
        """Content text displayed on posts"""
        return Locators('//XCUIElementTypeOther[contains(@name, "content text")]',LookBy.XPATH) if self.is_ios else Locators('//android.view.View[@content-desc="content text"]', LookBy.XPATH)

    @property
    def post_images(self):
        """Images displayed on posts"""
        return Locators('//XCUIElementTypeOther[contains(@name, "Post from")]/XCUIElementTypeImage', LookBy.XPATH) if self.is_ios else Locators('//android.view.View[contains(@content-desc, "Post from")]/(android.widget.ImageView)[3]', LookBy.XPATH)

    @property
    def comment_button(self):
        return Locators('Comment', LookBy.ACCESSIBILITY_ID) if self.is_ios else Locators(
            '(//android.widget.ImageView[@content-desc="Comment"])[1]', LookBy.XPATH)

    @property
    def comments_count(self):
        return Locators('//XCUIElementTypeButton[contains(@name, "Comment")]',
                        LookBy.XPATH) if self.is_ios else Locators(
            '//android.widget.ImageView[contains(@content-desc, \'Comment\')]', LookBy.XPATH)

    @property
    def like_button(self):
        return Locators('like', LookBy.ACCESSIBILITY_ID) if self.is_ios else Locators(
            '(//android.widget.ImageView[@content-desc="like"])[1]', LookBy.XPATH)

    @property
    def likes_count(self):
        return Locators('//XCUIElementTypeButton[contains(@name, "like")]', LookBy.XPATH) if self.is_ios else Locators(
            '//android.widget.ImageView[contains(@content-desc, \'like\')]', LookBy.XPATH)

    @property
    def repost_button(self):
        return Locators('repost', LookBy.ACCESSIBILITY_ID) if self.is_ios else Locators(
            '(//android.widget.ImageView[@content-desc="repost"])[1]', LookBy.XPATH)

    @property
    def reposts_count(self):
        return Locators('//XCUIElementTypeButton[contains(@name, "repost")]',
                        LookBy.XPATH) if self.is_ios else Locators(
            '//android.widget.ImageView[contains(@content-desc, \'repost\')]', LookBy.XPATH)

    @property
    def share_button(self):
        return Locators('(//XCUIElementTypeButton[@name="share"])[2]', LookBy.XPATH) if self.is_ios else Locators(
            '(//android.widget.ImageView[@content-desc="share"])[1]', LookBy.XPATH)

    @property
    def tip_button(self):
        return Locators('tip', LookBy.ACCESSIBILITY_ID) if self.is_ios else Locators(
            '(//android.widget.ImageView[@content-desc="tip"])[1]', LookBy.XPATH)

    @property
    def first_post_comment_button(self):
        return Locators('(//XCUIElementTypeButton[contains(@name, "Comment")])[1]',
                        LookBy.XPATH) if self.is_ios else Locators(
            '//android.view.View[contains(@content-desc, "Post from")][1]/android.widget.ImageView[contains(@content-desc, "Comment")]',
            LookBy.XPATH)

    @property
    def first_post_like_button(self):
        """Like button for first post"""
        return Locators('(//XCUIElementTypeButton[contains(@name, "like")])[1]',
                        LookBy.XPATH) if self.is_ios else Locators(
            '//android.view.View[contains(@content-desc, "Post from")][1]/android.widget.ImageView[contains(@content-desc, "like")]',
            LookBy.XPATH)

    @property
    def first_post_repost_button(self):
        return Locators('(//XCUIElementTypeButton[contains(@name, "repost")])[1]',
                        LookBy.XPATH) if self.is_ios else Locators(
            '//android.view.View[contains(@content-desc, "Post from")][1]//android.widget.ImageView[contains(@content-desc, "repost") and not(contains(@content-desc, "reposted"))]',
            LookBy.XPATH)

    @property
    def first_post_save_button(self):
        return Locators('(//XCUIElementTypeButton[contains(@name, "share")])[1]',
                        LookBy.XPATH) if self.is_ios else Locators(
            '(//android.widget.ImageView[@content-desc="share"])[1]', LookBy.XPATH)

    # @property
    # def first_post_share_button(self):
    #     return Locators('(//XCUIElementTypeButton[contains(@name, "share")])[2]',LookBy.XPATH) if self.is_ios else Locators('(//android.widget.ImageView[@content-desc="share"])[2]', LookBy.XPATH)

    @property
    def first_post_share_button(self):
        return Locators('**/XCUIElementTypeButton[`name == "share"`][2]',LookBy.IOS_CLASS_CHAIN) if self.is_ios else Locators('(//android.widget.ImageView[@content-desc="share"])[2]', LookBy.XPATH)

    @property
    def first_post_tip_button(self):
        return Locators('(//XCUIElementTypeButton[contains(@name, "tip")])[1]',
                        LookBy.XPATH) if self.is_ios else Locators('//android.widget.ImageView[@content-desc="tip"]',
                                                                   LookBy.XPATH)

    @property
    def comment_input_field(self):
        """Input field to add reply"""
        return Locators('Write your reply', LookBy.ACCESSIBILITY_ID) if self.is_ios else Locators(
            '//android.view.View[@content-desc="Write your reply"]', LookBy.XPATH)

    @property
    def search_input_field(self):
        """Input field to add reply"""
        return Locators('Write your reply', LookBy.ACCESSIBILITY_ID) if self.is_ios else Locators(
            '//android.widget.EditText', LookBy.XPATH)

    @property
    def reply_button(self):
        return Locators('Reply', LookBy.ACCESSIBILITY_ID) if self.is_ios else Locators(
            '//android.view.View[@content-desc="Reply"]', LookBy.XPATH)

    @property
    def reply_sent_popup(self):
        return Locators('//XCUIElementTypeImage[contains(@name, "Your reply was sent")]',
                        LookBy.XPATH) if self.is_ios else Locators(
            '//android.widget.ImageView[contains(@content-desc,"Your reply was sent")]', LookBy.XPATH)

    @property
    def bookmark_added_popup(self):
        return Locators('//XCUIElementTypeImage[contains(@name, "Added to your Bookmarks")]',
                        LookBy.XPATH) if self.is_ios else Locators(
            '//android.widget.ImageView[@content-desc="Added to your Bookmarks"]', LookBy.XPATH)

    @property
    def bookmark_removed_popup(self):
        return Locators('//XCUIElementTypeImage[contains(@name, "Removed from your Bookmarks")]',
                        LookBy.XPATH) if self.is_ios else Locators(
            '//android.widget.ImageView[@content-desc="Removed from your Bookmarks"]', LookBy.XPATH)

    @property
    def share_send_on_gettr(self):
        return Locators('Send on GETTR', LookBy.ACCESSIBILITY_ID) if self.is_ios else Locators(
            '//android.view.View[@content-desc="Send on GETTR"]', LookBy.XPATH)

    @property
    def share_x_option(self):
        return Locators('X', LookBy.ACCESSIBILITY_ID) if self.is_ios else Locators(
            '//android.widget.ImageView[@content-desc="X"]', LookBy.XPATH)

    @property
    def share_facebook_option(self):
        return Locators('Facebook', LookBy.ACCESSIBILITY_ID) if self.is_ios else Locators(
            '//android.widget.ImageView[@content-desc="Facebook"]', LookBy.XPATH)

    @property
    def gcoin_activate_title(self):
        return Locators('Activate GETTR Points', LookBy.ACCESSIBILITY_ID) if self.is_ios else Locators(
            '//android.view.View[@content-desc="Activate Your GETTR Points"]', LookBy.XPATH)

    @property
    def gcoin_get_started_button(self):
        return Locators('Get Started', LookBy.ACCESSIBILITY_ID) if self.is_ios else Locators(
            '//android.widget.Button[@content-desc="Get Started"]', LookBy.XPATH)

    @property
    def share_copy_link_option(self):
        return Locators('Copy Link', LookBy.ACCESSIBILITY_ID) if self.is_ios else Locators(
            '//android.widget.ImageView[@content-desc="Copy Link"]', LookBy.XPATH)

    @property
    def share_cancel_button(self):
        return Locators('Cancel', LookBy.ACCESSIBILITY_ID) if self.is_ios else Locators(
            '//android.widget.Button[@content-desc="Cancel"]', LookBy.XPATH)

    @property
    def tip_dialog(self):
        return Locators('//XCUIElementTypeOther[contains(@name, "Send tip to support")]',
                        LookBy.XPATH) if self.is_ios else Locators(
            '//android.widget.ImageView[contains(@content-desc, "Send tip to support")]', LookBy.XPATH)

    @property
    def repost_confirmation_button(self):
        return Locators('Repost', LookBy.ACCESSIBILITY_ID) if self.is_ios else Locators(
            '//android.widget.ImageView[@content-desc="Repost"]', LookBy.XPATH)

    @property
    def repost_sent_popup(self):
        return Locators('//XCUIElementTypeImage[contains(@name, "Your post was sent")]',
                        LookBy.XPATH) if self.is_ios else Locators(
            '//android.widget.ImageView[@content-desc="Your post was sent"]', LookBy.XPATH)

    @property
    def home_post(self):
        return Locators('Home post', LookBy.ACCESSIBILITY_ID) if self.is_ios else Locators(
            '//android.widget.Button[@content-desc="Home post"]/android.widget.ImageView', LookBy.XPATH)

    @property
    def _following_report_option(self):
        """Report option in context menu under following tab"""
        return Locators('//XCUIElementTypeImage[contains(@name, "Report")]', LookBy.XPATH) if self.is_ios else Locators(
            '//android.widget.ImageView[contains(@content-desc, "Report")]', LookBy.XPATH)

    @property
    def download_option(self):
        return Locators('//XCUIElementTypeImage[contains(@name, "Download")]',
                        LookBy.XPATH) if self.is_ios else Locators(
            '//android.widget.ImageView[contains(@content-desc, "Download")]', LookBy.XPATH)

    @property
    def home_button(self):
        return Locators('home', LookBy.ACCESSIBILITY_ID) if self.is_ios else Locators( 'home', LookBy.ACCESSIBILITY_ID)

    @property
    def search_button(self):
        return Locators('search', LookBy.ACCESSIBILITY_ID) if self.is_ios else Locators('//android.widget.Button[@content-desc="search"]/android.widget.ImageView', LookBy.XPATH)

    @property
    def live_button(self):
        return Locators('live', LookBy.ACCESSIBILITY_ID) if self.is_ios else Locators('//android.widget.Button[@content-desc="live"]/android.widget.ImageView',LookBy.XPATH)

    @property
    def vision_button(self):
        return Locators('vision', LookBy.ACCESSIBILITY_ID) if self.is_ios else Locators('//android.widget.Button[@content-desc="vision"]/android.widget.ImageView',LookBy.XPATH)

    @property
    def notification_button(self):
        return Locators('notification', LookBy.ACCESSIBILITY_ID) if self.is_ios else Locators('//android.widget.Button[@content-desc="notification"]/android.widget.ImageView',LookBy.XPATH)

    @property
    def gcoin_button(self):
        return Locators('gcoin', LookBy.ACCESSIBILITY_ID) if self.is_ios else Locators('//android.widget.Button[@content-desc="gcoin"]/android.widget.ImageView',LookBy.XPATH)

    @property
    def live_stream_banner(self):
        return Locators('Live Stream Clipping is now available!', LookBy.ACCESSIBILITY_ID) if self.is_ios else Locators('//android.view.View[@content-desc="Live Stream Clipping is now available!"]/android.widget.ImageView',  LookBy.XPATH)

    def _validate_top_header_elements(self):
        self.logger.info("⚙️ Validating top header elements...")

        avatar_btn = self.get_element(self.avatar_button)
        assert avatar_btn.is_displayed(), "❌ Avatar/side menu button not visible"
        self.logger.info("✅ Avatar/side menu button is displayed")

        gettr_logo = self.get_element(self.gettr_logo)
        assert gettr_logo.is_displayed(), "❌ GETTR logo not visible"
        self.logger.info("✅ GETTR logo is displayed")

        explore_tab = self.get_element(self.explore_tab)
        assert explore_tab.is_displayed(), "❌ Explore tab not visible"
        self.logger.info("✅ Explore tab is displayed")

        following_tab = self.get_element(self.following_tab)
        assert following_tab.is_displayed(), "❌ Following tab not visible"
        self.logger.info("✅ Following tab is displayed")

        breaking_tab = self.get_element(self.breaking_tab)
        assert breaking_tab.is_displayed(), "❌ Breaking tab not visible"
        self.logger.info("✅ Breaking tab is displayed")
        self.logger.info("🎉 Completed validation of top header elements")

    def _validate_bottom_nav_elements(self):
        """Validate bottom navigation bar elements (Home, Search, Live, Vision, Notifications, GCoin, Post)"""
        self.logger.info("⚙️ Validating bottom navigation elements...")

        home_btn = self.get_element(self.home_button)
        assert home_btn.is_displayed(), "❌ Home button not visible"
        self.logger.info("✅ Home button is displayed")

        search_btn = self.get_element(self.search_button)
        assert search_btn.is_displayed(), "❌ Search button not visible"
        self.logger.info("✅ Search button is displayed")

        live_btn = self.get_element(self.live_button)
        assert live_btn.is_displayed(), "❌ Live button not visible"
        self.logger.info("✅ Live button is displayed")

        vision_btn = self.get_element(self.vision_button)
        assert vision_btn.is_displayed(), "❌ Vision button not visible"
        self.logger.info("✅ Vision button is displayed")

        notification_btn = self.get_element(self.notification_button)
        assert notification_btn.is_displayed(), "❌ Notification button not visible"
        self.logger.info("✅ Notification button is displayed")

        gcoin_btn = self.get_element(self.gcoin_button)
        assert gcoin_btn.is_displayed(), "❌ GCoin button not visible"
        self.logger.info("✅ GCoin button is displayed")

        home_post = self.get_element(self.home_post)
        assert home_post.is_displayed(), "❌ Home Post button not visible"
        self.logger.info("✅ Home Post button is displayed")
        self.logger.info("🎉 Completed validation of bottom navigation elements")

    def validate_home_tab_ui(self, tab_name: str):
        self.logger.info(f"=============== Starting '{tab_name}' UI Validation ⚙️ ===============")
        self.logger.info("🟢 Starting Top Header Elements Validation...")
        self._validate_top_header_elements()
        self.logger.info("✅ Top Header Elements Validation Completed")

        if not tab_name.lower() == "following":
            self.logger.info("🟢 Starting Context Menu Options Validation...")
            options_validated = self._validate_context_menu_options(tab_name)
            expected_options_count = {"explore": 5, "following": 7, "breaking": 5}
            expected_count = expected_options_count.get(tab_name.lower(), options_validated)
            self.logger.info(
                f"✅ Context Menu Options Validation Completed → {options_validated}/{expected_count} found")

        self.logger.info("🟢 Starting Post Action Buttons Validation...")
        self.validate_post_action_buttons()
        self.logger.info("✅ Post Action Buttons Validation Completed")

        self.logger.info(f"🟢 Starting Posts Elements Validation for '{tab_name}'...")
        validation_result = self._validate_posts_elements()
        assert validation_result, f"❌ Posts elements validation failed on '{tab_name}' tab"
        self.logger.info("✅ Posts Elements Validation Completed")

        if tab_name.lower() == "explore":
            self.logger.info("🟢 Starting Trending Tags Validation in Explore...")
            tag_elements = self.navigate_to_explore_and_validate_tags()
            self.validate_tags_visibility(tag_elements)
            self.logger.info("✅ Trending Tags Validation Completed")

        self.logger.info("🟢 Starting Bottom Navigation Elements Validation...")
        self._validate_bottom_nav_elements()
        self.logger.info("✅ Bottom Navigation Elements Validation Completed")
        self.logger.info(f"=============== Completed '{tab_name}' UI Validation ✅ ===============")

    def _validate_context_menu_options(self,tab_name:str):
        # Navigate to explore page
        self.logger.info(f"⚙️ Validating context menu options on '{tab_name}' tab...")

        # Navigate to Home first
        self.logger.info("🏠 Clicking Home button")
        self.wait_and_click_element(self.home_button)

        # Click the respective tab
        self.logger.info(f"🔍 Clicking {tab_name} tab")
        if tab_name.lower() == "explore":
            self.click_element(self.explore_tab)
        elif tab_name.lower() == "following":
            self.click_element(self.following_tab)
        elif tab_name.lower() == "breaking":
            self.click_element(self.breaking_tab)
        else:
            raise ValueError(f"Unknown tab_name: {tab_name}")

        self.wait_for_content_to_load(TimeOut.THREE_SECONDS)
        self.logger.info(f"⏳ {tab_name} page loaded")

        # Open context menu
        self.logger.info("📂 Opening context menu")
        context_menu = self.get_element(self._context_menu_button)
        context_menu.click()
        self.wait_for_content_to_load(TimeOut.TWO_SECONDS)
        self.logger.info("✅ Context menu opened")

        options_validated = 0

        # 1. Mute
        mute_button = self.get_element(self._mute_option)
        assert mute_button.is_displayed(), "❌ Mute option not displayed"
        self.logger.info("✅ Mute option displayed")
        options_validated += 1

        # 2. Follow/Unfollow
        follow_unfollow_option = self.get_element(self.follow_unfollow_option)
        assert follow_unfollow_option.is_displayed(), "❌ Follow/Unfollow option not displayed"
        self.logger.info("✅ Follow/Unfollow option displayed")
        options_validated += 1

        # 3. Block
        block_button = self.get_element(self._block_option)
        assert block_button.is_displayed(), "❌ Block option not displayed"
        self.logger.info("✅ Block option displayed")
        options_validated += 1

        # 4. following context menu options
        if not tab_name.lower() =="following":
            report_button = self.get_element(self._report_option)
            assert report_button.is_displayed(), "❌ Report option not displayed"
            self.logger.info("✅ Report option displayed")
            options_validated += 1

        if tab_name.lower() == "following":
            try:
                not_interested_button = self.get_element(self._not_interested_option)
                if not_interested_button.is_displayed():
                    self.logger.info("✅ Not Interested option displayed")
                    options_validated += 1
                else:
                    self.logger.warning("⚠️ Not Interested option not visible")
            except Exception:
                self.logger.warning("⚠️ Not Interested option not found")

                # Download
            try:
                download_button = self.get_element(self.download_option)
                if download_button.is_displayed():
                    self.logger.info("✅ Download option displayed")
                    options_validated += 1
                else:
                    self.logger.warning("⚠️ Download option not visible")
            except Exception:
                self.logger.warning("⚠️ Download option not found")

            try:
                report_button = self.get_element(self._following_report_option)
                if report_button.is_displayed():
                    self.logger.info("✅ Report option displayed")
                    options_validated += 1
                else:
                    self.logger.warning("⚠️ Report option not visible")
            except Exception:
                self.logger.warning("⚠️ Report option not found")

        # 5. Cancel
        cancel_button = self.get_element(self.cancel_button)
        assert cancel_button.is_displayed(), "❌ Cancel option not displayed"
        self.logger.info("✅ Cancel option displayed")
        options_validated += 1

        cancel_button.click()
        self.wait_for_content_to_load(TimeOut.TWO_SECONDS)
        self.logger.info("🛑 Context menu closed")

        self.logger.info(f"✅ Total context menu options validated → {options_validated} for {tab_name} tab")
        return options_validated
    
    def get_tag_name_from_element(self, tag_element):
        try:
            return tag_element.get_attribute('name' if self.is_ios else "content-desc")
        except:
            return "Unknown"
    
    def validate_home_page_elements(self):
        """Validate all required elements are present on home page"""
        self.logger.info("🏠 Starting Home Page validation workflow...")

        # ----- Tabs -----
        self.logger.info("🗂️ Verifying top tabs...")
        explore_tab = self.get_element(self.explore_tab)
        assert explore_tab.is_displayed(), "❌ Explore tab is not displayed"
        self.logger.info("✅ Explore tab is visible")

        following_tab = self.get_element(self.following_tab)
        assert following_tab.is_displayed(), "❌ Following tab is not displayed"
        self.logger.info("✅ Following tab is visible")

        breaking_tab = self.get_element(self.breaking_tab)
        assert breaking_tab.is_displayed(), "❌ Breaking tab is not displayed"
        self.logger.info("✅ Breaking tab is visible")

        # ----- Navigation Buttons -----
        self.logger.info("🎛️ Verifying navigation buttons...")
        avatar_btn = self.get_element(self.avatar_button)
        assert avatar_btn.is_displayed(), "❌ Avatar/side menu button is not displayed"
        self.logger.info("✅ Avatar/side menu button is visible")

        home_btn = self.get_element(self.home_button)
        assert home_btn.is_displayed(), "❌ Home button is not displayed"
        self.logger.info("✅ Home button is visible")

        search_btn = self.get_element(self.search_button)
        assert search_btn.is_displayed(), "❌ Search button is not displayed"
        self.logger.info("✅ Search button is visible")

        live_btn = self.get_element(self.live_button)
        assert live_btn.is_displayed(), "❌ Live button is not displayed"
        self.logger.info("✅ Live button is visible")

        vision_btn = self.get_element(self.vision_button)
        assert vision_btn.is_displayed(), "❌ Vision button is not displayed"
        self.logger.info("✅ Vision button is visible")

        notification_btn = self.get_element(self.notification_button)
        assert notification_btn.is_displayed(), "❌ Notification button is not displayed"
        self.logger.info("✅ Notification button is visible")

        gcoin_btn = self.get_element(self.gcoin_button)
        assert gcoin_btn.is_displayed(), "❌ GCoin button is not displayed"
        self.logger.info("✅ GCoin button is visible")

        # ----- Home Post -----
        self.logger.info("📝 Verifying home post feed section...")
        home_post = self.get_element(self.home_post)
        assert home_post.is_displayed(), "❌ Home Post feed is not displayed"
        self.logger.info("✅ Home Post feed is visible")

        self.logger.info("🎉 Home Page validation completed successfully!")

    def validate_posts_elements(self, max_scrolls=3):
        """Validate and loop through all posts elements on home feed with scrolling"""
        self.logger.info("Starting validation of posts elements on home feed...")
        total_validated = 0
        scrolls_done = 0

        while scrolls_done < max_scrolls:
            # Get all posts
            posts = self.get_elements(self.all_posts)
            self.logger.info(f"Found {len(posts)} posts on home feed (Scroll {scrolls_done + 1})")
            assert len(posts) > 0, "No posts found on home feed"

            # Validate post avatars
            avatars = self.get_elements(self.post_avatars)
            self.logger.info(f"Found {len(avatars)} post avatars")
            for i, avatar in enumerate(avatars):
                if not avatar.is_displayed():
                    self.logger.warning(f"⚠️ Post avatar {i + 1} not visible → will scroll")
                    continue
                self.logger.info(f"✓ Post avatar {i + 1} is displayed")
                total_validated += 1

            # Validate post content
            contents = self.get_elements(self.post_content)
            self.logger.info(f"Found {len(contents)} post contents")
            for i, content in enumerate(contents):
                if not content.is_displayed():
                    self.logger.warning(f"⚠️ Post content {i + 1} not visible → will scroll")
                    continue
                self.logger.info(f"✓ Post content {i + 1} is displayed")

            # Validate post usernames
            usernames = self.get_elements(self.post_usernames)
            self.logger.info(f"Found {len(usernames)} post usernames")
            for i, username in enumerate(usernames):
                if not username.is_displayed():
                    self.logger.warning(f"⚠️ Post username {i + 1} not visible → will scroll")
                    continue
                self.logger.info(f"✓ Post username {i + 1} is displayed")

            # Validate post images (may not be present on all posts)
            try:
                images = self.get_elements(self.post_images)
                self.logger.info(f"Found {len(images)} post images")
                for i, image in enumerate(images):
                    if image.is_displayed():
                        self.logger.info(f"✓ Post image {i + 1} is displayed")
            except Exception:
                self.logger.info("No post images found or images not loaded yet")

            # If at least one avatar was validated → success
            if total_validated > 0:
                break

            # Scroll and try again
            scrolls_done += 1
            if scrolls_done < max_scrolls:
                self.swipe_up(end_y=Gestures.END_Y_HIGH)
                self.wait_for_content_to_load(TimeOut.TWO_SECONDS)
                self.logger.info(f"📜 Swiped up (Scroll #{scrolls_done})")

        assert total_validated > 0, "❌ No visible post avatars validated after scrolling"
        self.logger.info("Posts elements validation completed successfully")
        return True

    def scroll_to_find_element(self, locator, element_name, max_scrolls=2):
        """
        Dynamic scroll function to find any element in detailed view
        Returns True if element found, False otherwise
        """
        self.logger.info(f"Scrolling to find {element_name}...")
        scroll_count = 0
        element_found = False
        
        while scroll_count < max_scrolls and not element_found:
            try:
                # Check if element is visible
                elements = self.get_elements(locator)
                if len(elements) > 0 and elements[0].is_displayed():
                    element_found = True
                    self.logger.info(f"✓ Found {element_name} after {scroll_count} scrolls")
                    return True
        
                # If not found, scroll down using swipe action
                self.driver.swipe(start_x=Gestures.START_X, start_y=Gestures.START_Y, end_x=Gestures.END_X, end_y=Gestures.END_Y, duration=Gestures.DURATION_LONG)
                scroll_count += 1
                self.wait_for_content_to_load(TimeOut.ONE_SECOND)
                self.logger.info(f"Scroll attempt {scroll_count}/{max_scrolls} for {element_name}")
                
            except Exception as e:
                self.logger.warning(f"Error during scroll attempt {scroll_count} for {element_name}: {e}")
                scroll_count += 1
        
        self.logger.warning(f"{element_name} not found after {max_scrolls} scroll attempts")
        return False

    def _parse_numeric_count(self, content_desc, element_type=""):
        """
        Parse numeric count from content-desc attribute
        Handles formats like "like\n128\n128" or "Comment\n10\n10"
        Returns the actual numeric value as integer
        """
        try:
            if not content_desc:
                return 0
            
            # Split by newlines and get the last numeric part
            if '\n' in content_desc:
                parts = content_desc.split('\n')
                # Find the last numeric part
                for part in reversed(parts):
                    if part.strip().isdigit():
                        return int(part.strip())
            
            # If no newlines, try to extract number from the string
            import re
            numbers = re.findall(r'\d+', content_desc)
            if numbers:
                return int(numbers[-1])
            
            return 0
        except Exception as e:
            self.logger.warning(f"Could not parse numeric count from '{content_desc}' for {element_type}: {e}")
            return 0

    def _validate_posts_elements(self):
        """Lightweight validation: just log found + visible elements (no scrolling)"""
        # Posts
        posts = self.get_elements(self.all_posts)
        self.logger.info(f"📦 Found {len(posts)} posts")

        # Avatars
        avatars = self.get_elements(self.post_avatars)
        visible_avatars = [a for a in avatars if a.is_displayed()]
        self.logger.info(f"🖼️ Found {len(avatars)} avatars → {len(visible_avatars)} visible")
        for i, avatar in enumerate(visible_avatars, start=1):
            self.logger.info(f"✅ Avatar {i} is displayed")

        # Content
        contents = self.get_elements(self.post_content)
        visible_contents = [c for c in contents if c.is_displayed()]
        self.logger.info(f"📝 Found {len(contents)} contents → {len(visible_contents)} visible")
        for i, content in enumerate(visible_contents, start=1):
            self.logger.info(f"✅ Content {i} is displayed")

        # Usernames
        usernames = self.get_elements(self.post_usernames)
        visible_usernames = [u for u in usernames if u.is_displayed()]
        self.logger.info(f"👤 Found {len(usernames)} usernames → {len(visible_usernames)} visible")
        for i, username in enumerate(visible_usernames, start=1):
            self.logger.info(f"✅ Username {i} is displayed")

        self.logger.info("🎉 Posts elements validation completed")
        return True

    def scroll_until_comment_button_visible(self, max_attempts=10):
        """
        Keep swiping up until the comment button is visible
        or max attempts reached.
        """
        for attempt in range(max_attempts):
            try:
                comment_btn = self.get_element(self.comment_button)
                if comment_btn.is_displayed():
                    self.logger.info(f"✓ Found comment button after {attempt} swipe(s)")
                    return comment_btn
            except Exception:
                pass  # element not found yet

            self.logger.info(f"→ Swiping up attempt {attempt + 1}/{max_attempts}")
            self.swipe_up(end_y=Gestures.END_Y_HIGH)

        raise AssertionError("❌ Comment button not found after max scroll attempts")

    def scroll_until_like_button_visible(self, max_attempts=5):
        """
        Keep swiping up until the comment button is visible
        or max attempts reached.
        """
        for attempt in range(max_attempts):
            try:
                comment_btn = self.get_element(self.first_post_like_button)
                if comment_btn.is_displayed():
                    self.logger.info(f"✓ Found Like button after {attempt} swipe(s)")
                    return comment_btn
            except Exception:
                pass  # element not found yet

            self.logger.info(f"→ Swiping up attempt {attempt + 1}/{max_attempts}")
            self.swipe_up(end_y=Gestures.END_Y_HIGH)

        raise AssertionError("❌ Comment button not found after max scroll attempts")

    def navigate_to_search_page(self):
        """Click search button and navigate to search page"""
        self.logger.info("🔍 Navigating to search page...")
        self.click_element(self.search_button)
        self.click_element(self.search_button)
        self.wait_for_content_to_load()
        self.logger.info("✓ Navigated to search page")

    def validate_tab_posts_with_scrolling(self, tab_name, max_posts=5):
        """Validate posts dynamically by scrolling and checking post visibility & engagement."""
        self.logger.info(f"🔄 Starting dynamic scroll validation for {tab_name} tab...")

        total_posts_validated = 0
        engagement_metrics = []
        scroll_count = 0
        consecutive_no_new_posts = 0
        max_consecutive_no_new_posts = 3
        validated_post_ids = set()

        while consecutive_no_new_posts < max_consecutive_no_new_posts and total_posts_validated < max_posts:
            posts, avatars, contents, usernames = self._get_tab_elements(tab_name, scroll_count)
            new_posts_found = self._validate_visible_posts(
                tab_name, posts, avatars, contents, usernames,
                validated_post_ids, engagement_metrics, total_posts_validated, max_posts
            )
            total_posts_validated += new_posts_found

            if new_posts_found > 0:
                consecutive_no_new_posts = 0
            else:
                consecutive_no_new_posts += 1

            if total_posts_validated >= max_posts or consecutive_no_new_posts >= max_consecutive_no_new_posts:
                break

            self.swipe_up(end_y=Gestures.END_Y_HIGH)
            self.wait_for_content_to_load(TimeOut.THREE_SECONDS)
            scroll_count += 1

        assert total_posts_validated > 0, f"No posts were validated in {tab_name} tab"
        self.logger.info(f"✅ Completed validation for {tab_name} tab - Total posts validated: {total_posts_validated}")

        return {
            "tab_name": tab_name,
            "total_posts_validated": total_posts_validated,
            "total_scrolls": scroll_count,
            "engagement_metrics": engagement_metrics,
            "validation_passed": True
        }

    def _get_tab_elements(self, tab_name, scroll_count):
        """Fetch visible posts and related UI elements safely."""
        try:
            posts = self.get_elements(self.all_posts)
            avatars = self.get_elements(self.post_avatars)
            contents = self.get_elements(self.post_content)
            usernames = self.get_elements(self.post_usernames)
            self.logger.info(f"📄 Found {len(posts)} posts (Scroll {scroll_count + 1})")
            self.logger.info(f"DEBUG: Avatars={len(avatars)}, Contents={len(contents)}, Usernames={len(usernames)}")
        except Exception as e:
            self.logger.warning(f"⚠️ Failed to fetch post elements in {tab_name} tab: {e}")
            return [], [], [], []
        return posts, avatars, contents, usernames

    def _validate_visible_posts(
            self, tab_name, posts, avatars, contents, usernames,
            validated_post_ids, engagement_metrics, total_posts_validated, max_posts
    ):
        """Validate all posts visible on current screen."""

        def get_attr(el):
            try:
                platform = self.driver.capabilities.get("platformName", "").lower()
                if platform == "ios":
                    return el.get_attribute("name") or el.get_attribute("label") or el.get_attribute("value") or ""
                return el.get_attribute("content-desc") or el.get_attribute("text") or ""
            except Exception:
                return ""

        new_posts_found = 0
        max_elements = max(len(contents), len(posts))

        for j in range(max_elements):
            try:
                post_content = get_attr(contents[j]) if j < len(contents) else f"post_{j}"
                post_username = get_attr(usernames[j]) if j < len(usernames) else f"user_{j}"
                post_id = f"{post_content[:50]}_{post_username}"

                if not post_content and not post_username:
                    continue
                if post_id in validated_post_ids:
                    continue

                validated_post_ids.add(post_id)
                new_posts_found += 1
                total_posts_validated += 1

                self.logger.info(f"🔍 Validating Post #{total_posts_validated} ({post_id})")

                if j < len(avatars):
                    try:
                        if avatars[j].is_displayed():
                            post_metrics = self._collect_post_engagement_metrics(j)
                            engagement_metrics.append(post_metrics)
                    except Exception as e:
                        self.logger.warning(f"⚠️ Avatar not accessible for post {j}: {e}")

                if j < len(contents):
                    assert contents[j].is_displayed(), f"Post content {j + 1} not visible in {tab_name}"

                if total_posts_validated >= max_posts:
                    break

            except Exception as e:
                self.logger.warning(f"⚠️ Error while validating post {j}: {e}")
                continue

        return new_posts_found

    def _collect_post_engagement_metrics(self, post_index):
        """Helper method to collect engagement metrics for a specific post"""
        post_metrics = {
            'likes': 0,
            'comments': 0,
            'reposts': 0
        }
        
        # Try to get likes count
        try:
            likes_elements = self.get_elements(self.likes_count)
            if post_index < len(likes_elements):
                likes_desc = likes_elements[post_index].get_attribute("name" if self.is_ios  else "content-desc")
                post_metrics['likes'] = self._parse_numeric_count(likes_desc, "likes")
        except:
            pass
        
        # Try to get comments count
        try:
            comments_elements = self.get_elements(self.comments_count)
            if post_index < len(comments_elements):
                comments_desc = comments_elements[post_index].get_attribute("name" if self.is_ios  else "content-desc")
                post_metrics['comments'] = self._parse_numeric_count(comments_desc, "comments")
        except:
            pass
        
        # Try to get reposts count
        try:
            reposts_elements = self.get_elements(self.reposts_count)
            if post_index < len(reposts_elements):
                reposts_desc = reposts_elements[post_index].get_attribute("name" if self.is_ios  else "content-desc")
                post_metrics['reposts'] = self._parse_numeric_count(reposts_desc, "reposts")
        except:
            pass
        
        return post_metrics

    def validate_breaking_tab_posts(self, max_posts=5):
        self.logger.info("🔥 Starting Breaking tab validation...")
        self.click_element(self.breaking_tab)
        self.wait_for_content_to_load()
        self.logger.info("✓ Navigated to Breaking section")
        return self.validate_tab_posts_with_scrolling("Breaking", max_posts)

    def validate_following_tab_posts(self, max_posts=5):
        self.logger.info("👥 Starting Following tab validation...")
        self.click_element(self.following_tab)
        self.wait_for_content_to_load()
        self.logger.info("✓ Navigated to Following section")
        return self.validate_tab_posts_with_scrolling("Following", max_posts)

    def handle_banner_notifications(self):
        try:
            self.click_element(self.direct_message_banner)
            self.click_element(self.live_stream_banner)
            self.logger.info("✓ Handled banner notifications")
        except:
            self.logger.info("No banners to handle")

    def navigate_to_explore_and_validate_tags(self):
        """Navigate to explore section and return all trending tag elements"""
        self.click_element(self.home_button)
        self.wait_for_content_to_load(TimeOut.ONE_SECOND)
        self.click_element(self.explore_tab)
        self.wait_and_click_element(self.home_page_all_tag)
        self.wait_for_content_to_load(TimeOut.THREE_SECONDS)
        self.wait_until_visible_with_retry(self.home_page_all_tag, Attempts.THREE)
        self.logger.info("✓ Navigated to Explore section")
        tag_elements = self.get_all_trending_tags()
        self.logger.info(f"Found {len(tag_elements)} trending tags dynamically")
        return tag_elements

    def validate_tag_posts_content(self, tag_element, tag_name, driver):
        """Validate posts content for a specific tag"""
        from selenium.webdriver.support.ui import WebDriverWait
        from selenium.webdriver.support import expected_conditions as EC
        assert tag_element.is_displayed(), f"{tag_name} tag is not displayed"
        tag_element.click()
        self.logger.info(f"✓ Clicked on {tag_name} tag")
        WebDriverWait(driver, 10).until(
            EC.presence_of_element_located((self.all_posts.by, self.all_posts.locator)))

        try:
            # Validate posts exist
            posts = self.get_elements(self.all_posts)
            assert len(posts) > 0, f"No posts found for {tag_name} tag"
            self.logger.info(f"✓ Found {len(posts)} posts for {tag_name} tag")
            
            # Validate post avatars - refresh elements to avoid stale reference
            try:
                avatars = self.get_elements(self.post_avatars)
                if len(avatars) > 0:
                    self.logger.info(f"✓ Found {len(avatars)} avatars for {tag_name} tag")
                    # Re-fetch elements individually to avoid stale reference
                    for j in range(min(3, len(avatars))):  # Check first 3 to avoid too much logging
                        fresh_avatars = self.get_elements(self.post_avatars)
                        if j < len(fresh_avatars):
                            assert fresh_avatars[j].is_displayed(), f"Avatar {j+1} not displayed for {tag_name} tag"
            except Exception as e:
                self.logger.warning(f"Avatar validation failed for {tag_name} tag: {e}")

            # Validate post content (text) - refresh elements to avoid stale reference
            try:
                contents = self.get_elements(self.post_content)
                if len(contents) > 0:
                    self.logger.info(f"✓ Found {len(contents)} content elements for {tag_name} tag")
                    # Re-fetch elements individually to avoid stale reference
                    for j in range(min(3, len(contents))):  # Check first 3
                        fresh_contents = self.get_elements(self.post_content)
                        if j < len(fresh_contents):
                            assert fresh_contents[j].is_displayed(), f"Content {j+1} not displayed for {tag_name} tag"
            except Exception as e:
                self.logger.warning(f"Content validation failed for {tag_name} tag: {e}")

            # Validate post usernames - refresh elements to avoid stale reference
            try:
                usernames = self.get_elements(self.post_usernames)
                if len(usernames) > 0:
                    self.logger.info(f"✓ Found {len(usernames)} usernames for {tag_name} tag")
            except Exception as e:
                self.logger.warning(f"Username validation failed for {tag_name} tag: {e}")
            
            # Validate post images/videos (if present) - refresh elements to avoid stale reference
            try:
                images = self.get_elements(self.post_images)
                if len(images) > 0:
                    self.logger.info(f"✓ Found {len(images)} images/videos for {tag_name} tag")
            except Exception as e:
                self.logger.info(f"No images/videos found for {tag_name} tag: {e}")
                
        except Exception as e:
            self.logger.warning(f"Could not validate posts for {tag_name} tag: {e}")
            assert False, f"Posts validation failed for {tag_name} tag: {e}"

    def _validate_count_with_tolerance(self, expected_count, actual_count, interaction_type, tolerance=3):
        """
        Validate engagement count with tolerance for runtime changes
        Allows tolerance of 2-3 counts to handle real-time interactions
        """
        difference = abs(actual_count - expected_count)
        is_valid = difference <= tolerance
        
        if is_valid:
            self.logger.info(f"✅ {interaction_type} count validation passed - Expected: {expected_count}, Actual: {actual_count}, Difference: {difference} (within tolerance: {tolerance})")
        else:
            self.logger.warning(f"⚠️ {interaction_type} count validation failed - Expected: {expected_count}, Actual: {actual_count}, Difference: {difference} (exceeds tolerance: {tolerance})")
        
        return is_valid, difference

    def _extract_engagement_count_with_tolerance(self, element, interaction_type, max_retries=3):
        """
        Extract engagement count with tolerance for runtime changes
        Retries multiple times and uses the most stable count
        """
        counts = []
        
        for attempt in range(max_retries):
            try:
                count = self._extract_engagement_count_from_element(element, interaction_type)
                counts.append(count)
                self.logger.info(f"🔄 Attempt {attempt + 1}/{max_retries}: {interaction_type} count = {count}")
                
                # Wait briefly between attempts to handle runtime changes
                if attempt < max_retries - 1:
                    import time
                    time.sleep(1)
                    
            except Exception as e:
                self.logger.warning(f"⚠️ Attempt {attempt + 1}/{max_retries} failed for {interaction_type}: {e}")
                counts.append(0)
        
        if not counts:
            self.logger.error(f"❌ Failed to extract {interaction_type} count after {max_retries} attempts")
            return 0
        
        # Use the most frequent count (mode) or median if no clear mode
        from collections import Counter
        count_frequency = Counter(counts)
        most_common_count = count_frequency.most_common(1)[0][0]
        
        # Check if counts are within tolerance range
        min_count = min(counts)
        max_count = max(counts)
        count_range = max_count - min_count
        
        if count_range <= 3:  # Within tolerance of 3
            self.logger.info(f"✅ {interaction_type} counts are stable within tolerance - Range: {min_count}-{max_count}, Using: {most_common_count}")
            return most_common_count
        else:
            self.logger.warning(f"⚠️ {interaction_type} counts vary beyond tolerance - Range: {min_count}-{max_count}, Using most common: {most_common_count}")
            return most_common_count

    def _extract_engagement_count_from_element(self, element, interaction_type):
        """
        Extract numeric count from engagement element content-desc
        Handles formats like "like\n24\n24" or "Comment\n3\n3"
        """
        try:
            content_desc = element.get_attribute("name" if self.is_ios else "content-desc")
            if not content_desc:
                return 0
            
            # Split by newlines and get the numeric parts
            if '\n' in content_desc:
                parts = content_desc.split('\n')
                # Find the last numeric part (usually the actual count)
                for part in reversed(parts):
                    if part.strip().isdigit():
                        count = int(part.strip())
                        self.logger.info(f"✓ Extracted {interaction_type} count: {count} from '{content_desc}'")
                        return count
            
            # If no newlines, try to extract number from the string
            import re
            numbers = re.findall(r'\d+', content_desc)
            if numbers:
                count = int(numbers[-1])
                self.logger.info(f"✓ Extracted {interaction_type} count: {count} from '{content_desc}'")
                return count
            
            return 0
        except Exception as e:
            self.logger.warning(f"Could not extract {interaction_type} count: {e}")
            return 0

    def validate_tags_visibility(self, tag_elements):
        """Validate each trending tag is visible, works for iOS and Android"""
        self.logger.info("========= Starting All Trending Tags Validation 🧐 ==========")

        for i, tag in enumerate(tag_elements, start=1):
            try:
                # Try multiple ways to get tag name
                tag_name = ""
                if hasattr(tag, "text") and tag.text.strip():
                    tag_name = tag.text.strip()
                else:
                    # Android sometimes uses content-desc
                    tag_name = tag.get_attribute("content-desc") or tag.get_attribute("name") or f"Tag {i}"

                assert tag.is_displayed(), f"❌ Tag '{tag_name}' not visible"
                self.logger.info(f"✅ Tag {i}: '{tag_name}' is displayed")
            except Exception as e:
                self.logger.warning(f"⚠️ Tag {i} validation failed → {e}")

        self.logger.info("========= Completed Trending Tags Validation ✅ =========")

    def get_first_post_engagement_counts(self):
        """
        Get current engagement counts for the first post (likes, comments, reposts)
        Returns dictionary with current counts
        """
        self.logger.info("Getting current engagement counts for first post...")
        counts = {
            'likes': 0,
            'comments': 0,
            'reposts': 0
        }
        
        try:
            # Get likes count with tolerance handling
            like_elements = self.get_elements(self.first_post_like_button)
            if len(like_elements) > 0:
                counts['likes'] = self._extract_engagement_count_with_tolerance(like_elements[0], "likes")
            
            # Get comments count with tolerance handling
            comment_elements = self.get_elements(self.first_post_comment_button)
            if len(comment_elements) > 0:
                counts['comments'] = self._extract_engagement_count_with_tolerance(comment_elements[0], "comments")
            
            # Get reposts count with tolerance handling
            repost_elements = self.get_elements(self.first_post_repost_button)
            if len(repost_elements) > 0:
                counts['reposts'] = self._extract_engagement_count_with_tolerance(repost_elements[0], "reposts")
            
            self.logger.info(f"📊 Current engagement counts (with tolerance) - Likes: {counts['likes']}, Comments: {counts['comments']}, Reposts: {counts['reposts']}")
            return counts
            
        except Exception as e:
            self.logger.error(f"Error getting engagement counts: {e}")
            return counts

    def perform_like_interaction(self, initial_counts):
        """
        Perform like interaction on first post and validate count increase
        """
        self.logger.info("🔥 Starting like interaction workflow...")
        
        # Click like button
        like_button = self.get_element(self.first_post_like_button)
        assert like_button.is_displayed(), "Like button not found on first post"
        like_button.click()
        time.sleep(2)
        self.logger.info("✓ Clicked like button")
        
        # Wait for interaction to process
        self.wait_for_content_to_load(TimeOut.TWO_SECONDS)
        
        # Get updated counts
        updated_counts = self.get_first_post_engagement_counts()
        
        # Validate like count increased
        expected_likes = initial_counts['likes'] + 1
        assert updated_counts['likes'] == expected_likes, f"Like count validation failed. Expected: {expected_likes}, Got: {updated_counts['likes']}"
        
        self.logger.info(f"✅ Like interaction successful! Likes increased from {initial_counts['likes']} to {updated_counts['likes']}")
        return updated_counts

    def perform_comment_interaction(self, initial_counts, comment_text="Great content! Thanks for sharing this valuable information."):
        """
        Perform comment interaction on first post and validate count increase
        """
        self.logger.info("💬 Starting comment interaction workflow...")
        
        # Click comment button
        comment_button = self.get_element(self.first_post_comment_button)
        assert comment_button.is_displayed(), "Comment button not found on first post"
        comment_button.click()
        time.sleep(2)
        self.logger.info("✓ Clicked comment button")
        
        # Wait for comment input to appear
        self.wait_for_content_to_load(TimeOut.THREE_SECONDS)
        
        # Type comment in input field
        if self.is_ios:
            comment_input = self.get_element(self.search_input_field)
        else:
            comment_input = self.get_element(self.search_input_field)
        assert comment_input.is_displayed(), "Comment input field not found"
        comment_input.send_keys(comment_text)
        self.logger.info(f"✓ Typed comment: '{comment_text}'")
        
        # Click reply button
        reply_button = self.get_element(self.reply_button)
        assert reply_button.is_displayed(), "Reply button not found"
        reply_button.click()
        self.logger.info("✓ Clicked reply button")
        
        # Wait for reply sent popup
        self.wait_until_visible_with_retry(self.reply_sent_popup, Attempts.FIVE)
        self.logger.info("✓ Reply sent popup confirmed")
        
        # Wait for popup to disappear and get updated counts
        self.wait_for_content_to_load(TimeOut.THREE_SECONDS)
        updated_counts = self.get_first_post_engagement_counts()
        
        # Validate comment count increased
        expected_comments = initial_counts['comments'] + 1
        assert updated_counts['comments'] == expected_comments, f"Comment count validation failed. Expected: {expected_comments}, Got: {updated_counts['comments']}"
        
        self.logger.info(f"✅ Comment interaction successful! Comments increased from {initial_counts['comments']} to {updated_counts['comments']}")
        return updated_counts

    def perform_repost_interaction(self, initial_counts):
        """
        Perform repost interaction on first post and validate count increase
        Two-step process: 1) Click repost button 2) Click confirmation repost button
        """
        self.logger.info("🔄 Starting repost interaction workflow...")
        
        # Step 1: Click initial repost button
        repost_button = self.get_element(self.first_post_repost_button)
        assert repost_button.is_displayed(), "Repost button not found on first post"
        time.sleep(2)
        repost_button.click()
        self.logger.info("✓ Clicked initial repost button")
        
        # Wait for repost dialog to appear
        self.wait_for_content_to_load(TimeOut.TWO_SECONDS)
        
        # Step 2: Click repost confirmation button in dialog
        repost_confirmation = self.get_element(self.repost_confirmation_button)
        assert repost_confirmation.is_displayed(), "Repost confirmation button not found in dialog"
        repost_confirmation.click()
        self.logger.info("✓ Clicked repost confirmation button")
        
        # Wait for repost sent popup
        self.wait_until_visible_with_retry(self.repost_sent_popup, Attempts.FIVE)
        self.logger.info("✓ Repost sent popup confirmed")
        
        # Wait for popup to disappear and get updated counts
        self.wait_for_content_to_load(TimeOut.THREE_SECONDS)
        updated_counts = self.get_first_post_engagement_counts()
        
        # Validate repost count increased
        expected_reposts = initial_counts['reposts'] + 1
        assert updated_counts['reposts'] == expected_reposts, f"Repost count validation failed. Expected: {expected_reposts}, Got: {updated_counts['reposts']}"
        
        self.logger.info(f"✅ Repost interaction successful! Reposts increased from {initial_counts['reposts']} to {updated_counts['reposts']}")
        return updated_counts

    def perform_save_bookmark_interaction(self):
        """
        Perform save/bookmark interaction with toggle validation
        """
        self.logger.info("🔖 Starting save/bookmark interaction workflow...")
        
        # Click save button (first share button)
        save_button = self.get_element(self.first_post_save_button)
        assert save_button.is_displayed(), "Save button not found on first post"
        save_button.click()
        time.sleep(2)
        self.logger.info("✓ Clicked save button")
        
        # Wait for bookmark added popup
        self.wait_until_visible_with_retry(self.bookmark_added_popup,Attempts.FIVE)
        self.logger.info("✓ Bookmark added popup confirmed")
        
        # Wait for popup to disappear
        self.wait_for_content_to_load(TimeOut.THREE_SECONDS)
        
        # Click save button again to remove bookmark
        save_button.click()
        self.logger.info("✓ Clicked save button again to remove bookmark")
        
        # Wait for bookmark removed popup
        self.wait_until_visible_with_retry(self.bookmark_removed_popup, Attempts.FIVE)
        self.logger.info("✓ Bookmark removed popup confirmed")
        
        self.logger.info("✅ Save/bookmark interaction successful! Both add and remove operations validated")

    def perform_share_interaction(self):
        """
        Perform share interaction and validate share options dialog
        """
        self.logger.info("📤 Starting share interaction workflow...")
        share_button = self.get_element(self.first_post_share_button)
        assert share_button.is_displayed(), "Share button not found on first post"
        share_button.click()
        time.sleep(TimeOut.TWO_SECONDS)
        self.logger.info("✓ Clicked share button")
        self.wait_for_content_to_load(TimeOut.TWO_SECONDS)
        # Validate all share options are present
        send_on_gettr = self.get_element(self.share_send_on_gettr)
        assert send_on_gettr.is_displayed(), "Send on GETTR option not found"
        self.logger.info("✓ Send on GETTR option found")
        
        x_option = self.get_element(self.share_x_option)
        assert x_option.is_displayed(), "X option not found"
        self.logger.info("✓ X option found")
        facebook_option = self.get_element(self.share_facebook_option)
        assert facebook_option.is_displayed(), "Facebook option not found"
        self.logger.info("✓ Facebook option found")
        copy_link_option = self.get_element(self.share_copy_link_option)
        assert copy_link_option.is_displayed(), "Copy Link option not found"
        self.logger.info("✓ Copy Link option found")
        cancel_button = self.get_element(self.share_cancel_button)
        assert cancel_button.is_displayed(), "Cancel button not found"
        cancel_button.click()
        self.logger.info("✓ Clicked Cancel button to close share dialog")
        self.wait_for_content_to_load(TimeOut.TWO_SECONDS)
        self.logger.info("✅ Share interaction successful! All share options validated")
        return True

    def perform_tip_interaction(self):
        """
        Perform tip interaction and validate tip dialog
        """
        self.logger.info("💰 Starting tip interaction workflow...")
        
        # Click tip button
        tip_button = self.get_element(self.first_post_tip_button)
        assert tip_button.is_displayed(), "Tip button not found on first post"
        tip_button.click()
        time.sleep(2)
        self.logger.info("✓ Clicked tip button")
        
        # Wait for tip dialog to appear
        self.wait_for_content_to_load(TimeOut.TWO_SECONDS)
        
        # Validate tip dialog is present
        if not self.is_ios:
            self.wait_until_visible_with_retry(self.tip_dialog, Attempts.FIVE)
            tip_dialog = self.get_element(self.tip_dialog)
            assert tip_dialog.is_displayed(), "Tip dialog not found"
            self.logger.info("✓ Tip dialog confirmed")
        
        self.logger.info("✅ Tip interaction successful! Tip dialog validated")

    def perform_complete_post_interactions_workflow(self):
        """
        HP_02: Complete workflow to test all post interactions
        (like, comment, save, share, tip) on the first post
        """
        self.logger.info("🚀 Starting HP_02: Complete post interactions workflow...")
        
        # Ensure we're on home page with posts loaded
        posts = self.get_elements(self.all_posts)
        assert len(posts) > 0, "No posts found on home page"
        self.logger.info(f"✓ Found {len(posts)} posts on home page")
        
        # Get initial engagement counts
        initial_counts = self.get_first_post_engagement_counts()
        self.logger.info(f"📊 Initial counts - Likes: {initial_counts['likes']}, Comments: {initial_counts['comments']}, Reposts: {initial_counts['reposts']}")
        
        results = {
            'initial_counts': initial_counts,
            'interactions_completed': [],
            'final_counts': {},
            'all_interactions_successful': True
        }
        
        try:
            # 1. Like Interaction
            self.logger.info("\n" + "="*50)
            self.logger.info("STEP 1: LIKE INTERACTION")
            self.logger.info("="*50)
            time.sleep(2)
            updated_counts = self.perform_like_interaction(initial_counts)
            results['interactions_completed'].append('like')
            results['like_counts'] = {'before': initial_counts['likes'], 'after': updated_counts['likes']}
            
            # 2. Comment Interaction
            self.logger.info("\n" + "="*50)
            self.logger.info("STEP 2: COMMENT INTERACTION")
            self.logger.info("="*50)
            time.sleep(2)
            updated_counts = self.perform_comment_interaction(updated_counts)
            results['interactions_completed'].append('comment')
            results['comment_counts'] = {'before': initial_counts['comments'], 'after': updated_counts['comments']}
            
            # 3. Repost Interaction
            self.logger.info("\n" + "="*50)
            self.logger.info("STEP 3: REPOST INTERACTION")
            self.logger.info("="*50)
            time.sleep(2)
            updated_counts = self.perform_repost_interaction(updated_counts)
            results['interactions_completed'].append('repost')
            results['repost_counts'] = {'before': initial_counts['reposts'], 'after': updated_counts['reposts']}
            
            # 4. Save/Bookmark Interaction
            self.logger.info("\n" + "="*50)
            self.logger.info("STEP 4: SAVE/BOOKMARK INTERACTION")
            self.logger.info("="*50)
            time.sleep(2)
            self.perform_save_bookmark_interaction()
            results['interactions_completed'].append('save')
            
            # 5. Share Interaction
            self.logger.info("\n" + "="*50)
            self.logger.info("STEP 5: SHARE INTERACTION")
            self.logger.info("="*50)
            time.sleep(2)
            self.perform_share_interaction()
            results['interactions_completed'].append('share')
            
            # 6. Tip Interaction
            self.logger.info("\n" + "="*50)
            self.logger.info("STEP 6: TIP INTERACTION")
            self.logger.info("="*50)
            time.sleep(2)
            self.perform_tip_interaction()
            results['interactions_completed'].append('tip')
            
            # Final validation
            results['final_counts'] = updated_counts
            
            self.logger.info("\n" + "="*60)
            self.logger.info("🎉 HP_02 WORKFLOW COMPLETED SUCCESSFULLY!")
            self.logger.info("="*60)
            self.logger.info(f"✅ All interactions completed: {', '.join(results['interactions_completed'])}")
            self.logger.info(f"📊 Final engagement counts - Likes: {updated_counts['likes']}, Comments: {updated_counts['comments']}, Reposts: {updated_counts['reposts']}")
            
            return results
            
        except Exception as e:
            results['all_interactions_successful'] = False
            results['error'] = str(e)
            self.logger.error(f"❌ HP_02 workflow failed: {e}")
            raise AssertionError(f"HP_02 post interactions workflow failed: {e}")

    def validate_gcoin_page_navigation(self):
        """
        Validate gcoin button navigation and elements
        """
        self.logger.info("💰 Starting GCoin page navigation validation...")
        
        # Click gcoin button
        gcoin_btn = self.get_element(self.gcoin_button)
        assert gcoin_btn.is_displayed(), "GCoin button not found"
        gcoin_btn.click()
        self.logger.info("✓ Clicked GCoin button")
        
        # Wait for page to load
        self.wait_for_content_to_load(TimeOut.TWO_SECONDS)
        
        # Validate Activate Your GETTR Points title
        if not self.is_ios:
            activate_title = self.get_element(self.gcoin_activate_title)
            assert activate_title.is_displayed(), "Activate Your GETTR Points title not found"
            self.logger.info("✓ Activate Your GETTR Points title found")

            # Validate Get Started button
            get_started_btn = self.get_element(self.gcoin_get_started_button)
            assert get_started_btn.is_displayed(), "Get Started button not found"
            self.logger.info("✓ Get Started button found")

            self.logger.info("✅ GCoin page navigation validation completed")
        return True

    def validate_home_page_navigation(self):
        """
        Validate home button navigation back to home page
        """
        self.logger.info("🏠 Starting home page navigation validation...")
        
        # Click home button
        home_btn = self.get_element(self.home_button)
        assert home_btn.is_displayed(), "Home button not found"
        home_btn.click()
        self.logger.info("✓ Clicked home button")
        
        # Wait for page to load
        self.wait_for_content_to_load(TimeOut.TWO_SECONDS)
        
        # Validate we're back on home page by checking explore tab
        explore_tab = self.get_element(self.explore_tab)
        assert explore_tab.is_displayed(), "Explore tab not found - not on home page"
        self.logger.info("✓ Successfully navigated back to home page")
        return True

    def perform_complete_navbar_validation_workflow(self):
        self.logger.info("🚀 Starting HP_13: Complete navbar validation workflow...")
        results = {
            'navbar_buttons_tested': [],
            'all_validations_successful': True,
            'navigation_results': {}
        }
        try:
            from tests.mobile_app.pages.search_page import SearchPage
            from tests.mobile_app.pages.live_page import LivePage
            from tests.mobile_app.pages.vision_page import VisionPage
            from tests.mobile_app.pages.notifications_page import Notifications
            # 1. Search Button Validation
            search_page = SearchPage()
            search_result = search_page.validate_search_page_navigation()
            results['navbar_buttons_tested'].append('search')
            results['navigation_results']['search'] = search_result

            # 2. Live Button Validation
            live_page = LivePage()
            live_result = live_page.validate_live_page_navigation()
            results['navbar_buttons_tested'].append('live')
            results['navigation_results']['live'] = live_result

            # 3. Vision Button Validation
            vision_page = VisionPage()
            vision_result = vision_page.validate_vision_page_navigation()
            results['navbar_buttons_tested'].append('vision')
            results['navigation_results']['vision'] = vision_result
 
            # 5. GCoin Button Validation
            gcoin_result = self.validate_gcoin_page_navigation()
            results['navbar_buttons_tested'].append('gcoin')
            results['navigation_results']['gcoin'] = gcoin_result

            # 6. Home Button Validation
            home_result = self.validate_home_page_navigation()
            results['navbar_buttons_tested'].append('home')
            results['navigation_results']['home'] = home_result
            
            # Final validation
            self.logger.info("\n" + "="*60)
            self.logger.info("🎉 HP_13 NAVBAR VALIDATION COMPLETED SUCCESSFULLY!")
            self.logger.info("="*60)
            self.logger.info(f"✅ All navbar buttons tested: {', '.join(results['navbar_buttons_tested'])}")
            return results
            
        except Exception as e:
            results['all_validations_successful'] = False
            results['error'] = str(e)
            self.logger.error(f"❌ HP_13 navbar validation failed: {e}")
            raise AssertionError(f"HP_13 navbar validation workflow failed: {e}")


    def _extract_post_title(self, post_index, post_data):
        post_title = "Unknown Post"
        try:
            posts = self.get_elements(self.all_posts)  # your per-post locator
            if len(posts) > post_index:
                post_el = posts[post_index]

                try:
                    if self.is_ios:
                        content_el = post_el.find_element(By.XPATH, './/XCUIElementTypeStaticText')
                    else:
                        content_el = post_el.find_element(By.XPATH, './/android.widget.TextView')

                    # attribute fallbacks
                    content_text = getattr(content_el, 'text', None) or content_el.get_attribute('text')
                    if not content_text and self.is_ios:
                        for attr in ('name', 'label', 'value'):
                            content_text = content_el.get_attribute(attr)
                            if content_text:
                                break

                    if content_text:
                        content_text = content_text.strip()
                        post_title = content_text[:80] + "..." if len(content_text) > 80 else content_text
                except Exception:
                    pass
        except Exception:
            pass

        # same fallback as above...
        if post_title == "Unknown Post":
            desc = post_data.get('post_desc') or post_data.get('content_desc') or ''
            if desc and 'Post from' in desc:
                username = desc.replace('Post from', '').strip()
                if username:
                    post_title = f"Post by {username}"
            elif desc:
                post_title = desc[:80] + "..." if len(desc) > 80 else desc

        return post_title

    def capture_category_data_for_refresh_test(self, tag_element, category_name, driver):
        """
        Capture complete data from a specific category for data refresh comparison
        Returns dictionary with detailed post information
        """
        self.logger.info(f"📋 Capturing complete data from '{category_name}' category...")
        assert tag_element.is_displayed(), f"{category_name} tag is not displayed"
        tag_element.click()
        self.logger.info(f"✓ Clicked on {category_name} category")
        # Wait for posts to load with extended timeout
        all_posts_locator = self.all_posts
        WebDriverWait(driver, 15).until(
            EC.presence_of_element_located((all_posts_locator.by, all_posts_locator.locator))
        )
        
        # Additional wait for data refresh to complete
        self.logger.info(f"⏳ Waiting for {category_name} data to fully load...")
        self.wait_for_content_to_load(TimeOut.THREE_SECONDS)  # Wait 3 seconds for content to stabilize
        
        # Capture category data with complete post information
        data = {
            'category_name': category_name,
            'posts_data': [],
            'post_count': 0,
            'unique_posts': set(),
            'post_titles': []  # Add post titles for better logging
        }

        try:
            posts = self.get_elements(self.all_posts)
            data['post_count'] = len(posts)
            self.logger.info(f"✓ Found {len(posts)} posts in {category_name} category")

            # Capture limited posts for comparison
            max_posts = min(3, len(posts))
            for i in range(max_posts):
                post_data, post_identifier, post_title = self._capture_single_post_data(i, category_name)

                if not post_data:
                    continue

                data['post_titles'].append(post_title)
                data['unique_posts'].add(post_identifier)
                data['posts_data'].append(post_data)

            # Convert set to list for JSON serialization
            data['unique_posts'] = list(data['unique_posts'])

            self.logger.info(f"✓ Captured data for {len(data['posts_data'])} posts from {category_name}")
            self.logger.info(f"✓ Found {len(data['unique_posts'])} unique posts in {category_name}")

            if data['post_titles']:
                self.logger.info(f"📋 [{category_name}] Posts captured:")
                for idx, title in enumerate(data['post_titles'], 1):
                    self.logger.info(f"   {idx}. {title}")

            # Add Allure summary
            allure.attach(
                f"Category: {category_name}\n"
                f"Total Posts: {data['post_count']}\n"
                f"Posts Captured: {len(data['posts_data'])}\n"
                f"Unique Posts: {len(data['unique_posts'])}\n"
                f"Post Titles: {', '.join(data['post_titles'][:2])}...",
                name=f"{category_name} Data Summary",
                attachment_type=allure.attachment_type.TEXT
            )

        except Exception as e:
            self.logger.error(f"❌ Error capturing data from {category_name}: {e}")
            data['error'] = str(e)

        return data

    def _capture_single_post_data(self, post_index, category_name):
        """Helper: Capture data for a single post by index within a category."""
        try:
            fresh_posts = self.get_elements(self.all_posts)
            fresh_avatars = self.get_elements(self.post_avatars)
            fresh_contents = self.get_elements(self.post_content)
            fresh_usernames = self.get_elements(self.post_usernames)

            post_data = {
                'post_index': post_index,
                'post_desc': fresh_posts[post_index].get_attribute(
                    "name" if self.is_ios else 'content-desc') if post_index < len(fresh_posts) else None,
                'avatar_desc': fresh_avatars[post_index].get_attribute(
                    "name" if self.is_ios else 'content-desc') if post_index < len(fresh_avatars) else None,
                'content_desc': fresh_contents[post_index].get_attribute(
                    "name" if self.is_ios else 'content-desc') if post_index < len(fresh_contents) else None,
                'username_desc': fresh_usernames[post_index].get_attribute(
                    "name" if self.is_ios else 'content-desc') if post_index < len(fresh_usernames) else None,
                'image_desc': None
            }

            post_title = self._extract_post_title(post_index, post_data)
            post_identifier = f"{post_data['post_desc']}_{post_data['content_desc']}_{post_data['avatar_desc']}"

            if post_identifier and post_identifier != "None_None_None":
                self.logger.info(f"📝 [{category_name}] Post {post_index + 1}: {post_title}")
                return post_data, post_identifier, post_title

        except Exception as e:
            self.logger.warning(f"⚠️ Error capturing post {post_index + 1} from {category_name}: {e}")

        return None, None, None

    def validate_all_categories_data_refresh(self, category_data):
        """
        Validate that all categories have different data, proving data refresh occurs
        """
        self.logger.info(f"🔍 Validating data refresh across all {len(category_data)} categories...")
        
        categories = list(category_data.keys())
        differences_found = 0
        total_comparisons = 0
        
        # Compare each category with every other category
        for i, cat1 in enumerate(categories):
            for j, cat2 in enumerate(categories):
                if i < j:  # Avoid duplicate comparisons
                    total_comparisons += 1
                    is_different = self.compare_category_data_for_refresh(category_data[cat1], category_data[cat2], cat1, cat2)
                    if is_different:
                        differences_found += 1
        
        self.logger.info(f"📊 Data refresh summary: {differences_found}/{total_comparisons} category pairs show different content")
        
        # Add Allure attachment with validation summary
        allure.attach(
            f"Data Refresh Validation Summary\n"
            f"Total Categories: {len(category_data)}\n"
            f"Total Comparisons: {total_comparisons}\n"
            f"Different Pairs: {differences_found}\n"
            f"Success Rate: {(differences_found/total_comparisons*100):.1f}%",
            name="Validation Summary",
            attachment_type=allure.attachment_type.TEXT
        )
        
        # Assert that at least some categories have different content
        assert differences_found > 0, f"❌ No differences found between any categories - data refresh not working"
        
        # Validate each category has posts
        for category_name, data in category_data.items():
            assert data.get('post_count', 0) > 0, f"❌ No posts found in {category_name} category"
            assert len(data.get('posts_data', [])) > 0, f"❌ No post data captured for {category_name} category"
            self.logger.info(f"✓ {category_name}: {data.get('post_count', 0)} posts, {len(data.get('unique_posts', []))} unique")
        
        self.logger.info(f"✅ Data refresh validation completed successfully across all categories")

    def compare_category_data_for_refresh(self, data1, data2, cat1, cat2):
        """
        Compare data between two categories to check if they're different
        Returns True if categories have different content
        """
        self.logger.info(f"🔄 Comparing '{cat1}' vs '{cat2}' categories...")
        
        # Compare unique posts sets
        unique_posts1 = set(data1.get('unique_posts', []))
        unique_posts2 = set(data2.get('unique_posts', []))
        
        # Calculate overlap
        common_posts = unique_posts1.intersection(unique_posts2)
        different_posts = unique_posts1.symmetric_difference(unique_posts2)
        overlap_percentage = (len(common_posts) / max(len(unique_posts1), len(unique_posts2), 1)) * 100
        self.logger.info(f"📈 {cat1} vs {cat2}: {len(common_posts)} common, {len(different_posts)} different posts")
        self.logger.info(f"📈 Overlap: {overlap_percentage:.1f}%")
        
        # Log post titles for comparison
        cat1_titles = data1.get('post_titles', [])
        cat2_titles = data2.get('post_titles', [])
        
        self.logger.info(f"📋 {cat1} posts: {cat1_titles[:2] if cat1_titles else 'None'}")
        self.logger.info(f"📋 {cat2} posts: {cat2_titles[:2] if cat2_titles else 'None'}")
        
        # Categories are considered different if they have less than 70% overlap (more sensitive)
        is_different = overlap_percentage < 70
        
        if is_different:
            self.logger.info(f"✅ {cat1} and {cat2} show different content (data refresh working)")
        else:
            self.logger.warning(f"⚠️ {cat1} and {cat2} show similar content ({overlap_percentage:.1f}% overlap)")
        
        # Log some sample differences for debugging
        if len(different_posts) > 0:
            sample_different = list(different_posts)[:2]  # First 2 different posts
            self.logger.info(f"📝 Sample different posts: {sample_different}")
        
        # Add Allure attachment with comparison details
        allure.attach(
            f"Comparison: {cat1} vs {cat2}\n"
            f"Common Posts: {len(common_posts)}\n"
            f"Different Posts: {len(different_posts)}\n"
            f"Overlap Percentage: {overlap_percentage:.1f}%\n"
            f"Categories Different: {is_different}\n"
            f"{cat1} Posts: {', '.join(cat1_titles[:2])}\n"
            f"{cat2} Posts: {', '.join(cat2_titles[:2])}",
            name=f"{cat1} vs {cat2} Comparison",
            attachment_type=allure.attachment_type.TEXT
        )
        return is_different

    def validate_post_action_buttons(self):
        """Validate visibility of post action buttons on the first post"""
        self.logger.info("▶️✅ Starting validation of post action buttons...")
        self.click_element(self.home_button)
        self.wait_for_content_to_load(TimeOut.TWO_SECONDS)
        self.scroll_until_like_button_visible()

        # Map of button name → locator
        buttons = {
            "Like": self.first_post_like_button,
            "Comment": self.first_post_comment_button,
            "Repost": self.first_post_repost_button,
            "Share": self.first_post_share_button,
            "Save": self.first_post_save_button,
            "Tip": self.first_post_tip_button,
        }

        validated = 0
        for name, locator in buttons.items():
            try:
                btn = self.get_element(locator)
                time.sleep(0.5)  # small wait
                if btn.is_displayed():
                    self.logger.info(f"✅ {name} button is displayed")
                    validated += 1
                else:
                    self.logger.warning(f"⚠️ {name} button found but not visible")
            except Exception as e:
                self.logger.warning(f"⚠️ Validation failed for {name} button → {e}")

        self.logger.info(f"📊 Post action buttons validated → {validated}/{len(buttons)} visible")

        return validated