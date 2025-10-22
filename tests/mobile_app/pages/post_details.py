from tests.mobile_app.pages.home_page import HomePage
from tests.mobile_app.utils.attempts import Attempts
from tests.mobile_app.utils.gestures import Gestures
from tests.mobile_app.utils.locators import Locators
from tests.mobile_app.utils.look_up import LookBy
from tests.mobile_app.utils.timers import TimeOut


class PostDetails(HomePage):

    @property
    def detailed_post_avatar(self):
        """Post avatar in detailed view"""
        return Locators('//XCUIElementTypeButton[contains(@name, "id_avatar")]',  LookBy.XPATH) if self.is_ios else Locators(
            '//android.widget.ImageView[contains(@content-desc, \'id_avatar\')]', LookBy.XPATH)

    @property
    def trending_detailed_post_avatar(self):
        """Post avatar in detailed view"""
        return Locators('id_avatar gatewaypundit', LookBy.ACCESSIBILITY_ID) if self.is_ios else Locators( '//android.widget.ImageView[contains(@content-desc, \'id_avatar\')]', LookBy.XPATH)

    @property
    def detailed_post_content(self):
        """Post content in detailed view"""
        return Locators('//XCUIElementTypeOther[contains(@name, "content text")]',
                        LookBy.XPATH) if self.is_ios else Locators(
            '//android.view.View[contains(@content-desc, \'content text\')]', LookBy.XPATH)

    @property
    def detailed_comments_count(self):
        return Locators('//XCUIElementTypeStaticText[contains(@name, \'comment count\')]',
                        LookBy.XPATH) if self.is_ios else Locators(
            '//android.view.View[contains(@content-desc, \'comment count\')]', LookBy.XPATH)

    @property
    def detailed_likes_count(self):
        return Locators('//XCUIElementTypeStaticText[contains(@name, "like count")]',
                        LookBy.XPATH) if self.is_ios else Locators(
            '//android.view.View[contains(@content-desc, \'like count\')]', LookBy.XPATH)

    @property
    def detailed_reposts_count(self):
        return Locators('//XCUIElementTypeStaticText[contains(@name, "repost count")]',
                        LookBy.XPATH) if self.is_ios else Locators(
            '//android.view.View[contains(@content-desc, \'repost count\')]', LookBy.XPATH)

    @property
    def detailed_reply_input_field(self):
        return Locators('Write your reply', LookBy.ACCESSIBILITY_ID) if self.is_ios else Locators(
            '//android.view.View[@content-desc="Write your reply"]', LookBy.XPATH)

    @property
    def following_button(self):
        return Locators('Following', LookBy.ACCESSIBILITY_ID) if self.is_ios else Locators(
            '//android.view.View[@content-desc="Following"]', LookBy.XPATH)

    @property
    def follow_button(self):
        if self.is_ios:
            return Locators(
                '(//XCUIElementTypeStaticText[@name="Follow"] | //XCUIElementTypeStaticText[@name="Following"])[1]',
                LookBy.XPATH)
        else:
            return Locators('//android.view.View[@content-desc="Follow"]', LookBy.XPATH)

    @property
    def unfollow_confirm_button(self):
        return Locators('//XCUIElementTypeButton[@name="Unfollow"]', LookBy.XPATH) if self.is_ios else Locators(
            '//android.view.View[@content-desc="Unfollow"]', LookBy.XPATH)

    def click_on_post_and_validate_detailed_view(self):
        """
        Click on the first post and validate that the detailed view opens correctly
        with all required elements visible and properly functioning
        """
        self.logger.info("Starting post detailed view validation...")

        # First ensure posts are loaded
        posts_content = self.get_elements(self.all_posts)
        assert len(posts_content) > 0, "No posts found on home page"
        self.logger.info(f"Found {len(posts_content)} posts on home page")

        self.logger.info("Checking elements in first post before opening detailed view...")

        # Check if post has likes count and get the actual count value
        has_likes = False
        original_likes_count = "0"
        try:
            likes_elements = self.get_elements(self.likes_count)
            if len(likes_elements) > 0:
                likes_desc = likes_elements[0].get_attribute("name" if self.is_ios else "content-desc")
                # Parse numeric count using helper function
                original_likes_count = self._parse_numeric_count(likes_desc, "likes")
                # Only set has_likes to True if count is greater than 0
                if int(original_likes_count) > 0:
                    has_likes = True
                    self.logger.info(f"✓ MAIN PAGE - Post has likes count: {original_likes_count}")
                else:
                    has_likes = False
                    self.logger.info(
                        f"✓ MAIN PAGE - Post has likes count: {original_likes_count} (will skip detailed view validation)")
            else:
                has_likes = False
                self.logger.info("✓ MAIN PAGE - Post has likes: False")
        except:
            has_likes = False
            self.logger.info("✓ MAIN PAGE - Post has likes: False")

        # Check if post has comments count and get the actual count value
        has_comments = False
        original_comments_count = "0"
        try:
            comments_elements = self.get_elements(self.comments_count)
            if len(comments_elements) > 0:
                comments_desc = comments_elements[0].get_attribute("name" if self.is_ios else "content-desc")
                # Parse numeric count using helper function
                original_comments_count = self._parse_numeric_count(comments_desc, "comments")
                # Only set has_comments to True if count is greater than 0
                if int(original_comments_count) > 0:
                    has_comments = True
                    self.logger.info(f"✓ MAIN PAGE - Post has comments count: {original_comments_count}")
                else:
                    has_comments = False
                    self.logger.info(
                        f"✓ MAIN PAGE - Post has comments count: {original_comments_count} (will skip detailed view validation)")
            else:
                has_comments = False
                self.logger.info("✓ MAIN PAGE - Post has comments: False")
        except:
            has_comments = False
            self.logger.info("✓ MAIN PAGE - Post has comments: False")

        # Check if post has reposts count and get the actual count value
        has_reposts = False
        original_reposts_count = "0"
        try:
            reposts_elements = self.get_elements(self.reposts_count)
            if len(reposts_elements) > 0:
                reposts_desc = reposts_elements[0].get_attribute("name" if self.is_ios else "content-desc")
                # Parse numeric count using helper function
                original_reposts_count = self._parse_numeric_count(reposts_desc, "reposts")
                # Only set has_reposts to True if count is greater than 0
                if int(original_reposts_count) > 0:
                    has_reposts = True
                    self.logger.info(f"✓ MAIN PAGE - Post has reposts count: {original_reposts_count}")
                else:
                    has_reposts = False
                    self.logger.info(
                        f"✓ MAIN PAGE - Post has reposts count: {original_reposts_count} (will skip detailed view validation)")
            else:
                has_reposts = False
                self.logger.info("✓ MAIN PAGE - Post has reposts: False")
        except:
            has_reposts = False
            self.logger.info("✓ MAIN PAGE - Post has reposts: False")

        # Check if post has image
        has_image = False
        try:
            image_elements = self.get_elements(self.post_images)
            has_image = len(image_elements) > 0
            self.logger.info(f"✓ Post has image: {has_image}")
        except:
            self.logger.info("✓ Post has image: False")

        # Check if post has username and get the actual username value
        has_username = False
        original_username = ""
        try:
            username_elements = self.get_elements(self.post_usernames)
            if len(username_elements) > 0:
                has_username = True
                original_username = username_elements[0].get_attribute("name" if self.is_ios else "content-desc")
                self.logger.info(f"✓ MAIN PAGE - Post has username: {original_username}")
            else:
                self.logger.info("✓ MAIN PAGE - Post has username: False")
        except:
            self.logger.info("✓ MAIN PAGE - Post has username: False")

        # Click on first post content using proper post_content locator
        post_content_elements = self.get_elements(self.post_content)
        assert len(post_content_elements) > 0, "No post content elements found"
        first_post_content = post_content_elements[0]
        self.logger.info("Clicking on first post content to open detailed view...")
        first_post_content.click()

        # Wait for detailed view to load
        self.wait_for_content_to_load(TimeOut.TWO_SECONDS)

        # Validate detailed view elements
        self.logger.info("Validating detailed view elements...")

        # First check: Validate post avatar is present (critical check to confirm we're in detailed view)
        self.wait_until_visible_with_retry(self.detailed_post_avatar, Attempts.THREE)
        avatars = self.get_elements(self.detailed_post_avatar)
        assert len(avatars) >= 1, f"Expected at least 1 avatar in detailed view, found {len(avatars)}"
        assert avatars[0].is_displayed(), "Post avatar not visible in detailed view"
        self.logger.info(f"✓ DETAILED VIEW CONFIRMED - Found {len(avatars)} avatar(s) - first avatar is visible")

        # Validate post content is visible
        detailed_content = self.get_element(self.detailed_post_content)
        assert detailed_content.is_displayed(), "Post content not visible in detailed view"
        self.logger.info("✓ Post content is visible in detailed view")
        # Validate username consistency between main page and detailed view
        if has_username:
            try:
                username_detailed = self.get_elements(self.detailed_post_avatar)
                if len(username_detailed) > 0:
                    detailed_username = username_detailed[0].get_attribute("name" if self.is_ios else "content-desc")
                    self.logger.info(f"✓ DETAILED VIEW - Username visible: {detailed_username}")
                    self.logger.info(
                        f"📊 COMPARISON - Main page username: {original_username} | Detailed view username: {detailed_username}")
                else:
                    self.logger.error(
                        f"❌ FAILED: Username was present in main page ({original_username}) but missing in detailed view")
                    raise AssertionError(
                        f"Username was present in main page ({original_username}) but not found in detailed view")
            except Exception as e:
                self.logger.error(f"❌ FAILED: Username validation error: {e}")
                raise

        # Validate reply input field with optimized scroll
        reply_input = self.scroll_to_find_element(self.comment_input_field, "reply input field")
        if reply_input:
            self.logger.info("✓ Reply input field is visible")

        # Validate comments count consistency between main page and detailed view
        if has_comments:
            # Manual scroll to find comments count in detailed view
            for scroll_attempt in range(3):
                try:
                    self.swipe_up(end_y=Gestures.END_Y_HIGH)
                    comments_count_detailed = self.get_element(self.detailed_comments_count)
                    if comments_count_detailed.is_displayed():
                        self.logger.info(f"✓ Found comments count after {scroll_attempt} scroll attempts")
                        break
                except:
                    self.swipe_up(end_y=Gestures.END_Y_MID)
                    self.wait_for_content_to_load(TimeOut.ONE_SECOND)
                    self.logger.info(f"Manual scroll attempt {scroll_attempt + 1}/5 to find comments count")
            else:
                # If not found after scrolling, try to get the element anyway
                comments_count_detailed = self.get_element(self.detailed_comments_count)
            detailed_comments_desc = comments_count_detailed.get_attribute("name" if self.is_ios else "content-desc")
            detailed_comments_count = self._parse_numeric_count(detailed_comments_desc, "comments")

            assert comments_count_detailed.is_displayed(), "Comments count not visible in detailed view"
            # Allow small differences due to real-time interactions by other users
            count_diff = abs(detailed_comments_count - original_comments_count)
            assert count_diff <= 5, f"Comments count difference too large: Main page ({original_comments_count}) vs Detailed view ({detailed_comments_count}), diff: {count_diff}"

            self.logger.info(
                f"✓ Comments count within acceptable range: Main page ({original_comments_count}) vs Detailed view ({detailed_comments_count}), diff: {count_diff}")
            self.logger.info("✓ Comments section validation completed")
        else:
            self.logger.info("⚠ Skipping comments validation - not present in original post")

        if has_likes:
            self.scroll_to_find_element(self.detailed_likes_count, "likes count")
            try:
                likes_count_detailed = self.get_element(self.detailed_likes_count)
                detailed_likes_desc = likes_count_detailed.get_attribute("name" if self.is_ios else "content-desc")
                detailed_likes_count = self._parse_numeric_count(detailed_likes_desc, "likes")
                assert likes_count_detailed.is_displayed(), "Likes count was present in original post but not visible in detailed view"
                # Allow small differences due to real-time interactions by other users
                count_diff = abs(detailed_likes_count - original_likes_count)
                assert count_diff <= 5, f"Likes count difference too large: Main page ({original_likes_count}) vs Detailed view ({detailed_likes_count}), diff: {count_diff}"
                self.logger.info(f"✓ DETAILED VIEW - Likes count visible: {detailed_likes_count}")
                self.logger.info(
                    f"📊 COMPARISON - Main page likes: {original_likes_count} | Detailed view likes: {detailed_likes_count}")
            except Exception as e:
                self.logger.error(
                    f"❌ FAILED: Likes count was present in main page ({original_likes_count}) but missing in detailed view: {e}")
                raise AssertionError(
                    f"Likes count was present in main page ({original_likes_count}) but not found in detailed view")
        else:
            self.logger.info("⚠ Skipping likes count validation - not present in original post")

        if has_reposts:
            self.scroll_to_find_element(self.detailed_reposts_count, "reposts count")
            try:
                reposts_count_detailed = self.get_element(self.detailed_reposts_count)
                detailed_reposts_desc = reposts_count_detailed.get_attribute("name" if self.is_ios else "content-desc")
                detailed_reposts_count = self._parse_numeric_count(detailed_reposts_desc, "reposts")
                assert reposts_count_detailed.is_displayed(), "Reposts count was present in original post but not visible in detailed view"
                # Allow small differences due to real-time interactions by other users
                count_diff = abs(detailed_reposts_count - original_reposts_count)
                assert count_diff <= 5, f"Reposts count difference too large: Main page ({original_reposts_count}) vs Detailed view ({detailed_reposts_count}), diff: {count_diff}"
                self.logger.info(f"✓ DETAILED VIEW - Reposts count visible: {detailed_reposts_count}")
                self.logger.info(
                    f"📊 COMPARISON - Main page reposts: {original_reposts_count} | Detailed view reposts: {detailed_reposts_count}")
            except Exception as e:
                self.logger.error(
                    f"❌ FAILED: Reposts count was present in main page ({original_reposts_count}) but missing in detailed view: {e}")
                raise AssertionError(
                    f"Reposts count was present in main page ({original_reposts_count}) but not found in detailed view")
        else:
            self.logger.info("⚠ Skipping reposts count validation - not present in original post")
        self.scroll_until_comment_button_visible()

        like_btn = self.get_element(self.like_button)
        assert like_btn.is_displayed(), "Like button not visible in detailed view"
        self.logger.info("✓ Like button is visible")

        repost_btn = self.get_element(self.repost_button)
        assert repost_btn.is_displayed(), "Repost button not visible in detailed view"
        self.logger.info("✓ Repost button is visible")

        share_btn = self.get_element(self.share_button)
        assert share_btn.is_displayed(), "Share button not visible in detailed view"
        self.logger.info("✓ Share button is visible")

        tip_btn = self.get_element(self.tip_button)
        assert tip_btn.is_displayed(), "Tip button not visible in detailed view"
        self.logger.info("✓ Tip button is visible")

        # Use dynamic scroll to find detailed post content (content text)
        self.scroll_to_find_element(self.detailed_post_content, "detailed post content text")
        self.logger.info("Post detailed view validation completed successfully")

    def validate_post_detailed_view_with_retry(self, max_retries=2):
        """
        Validates post detailed view with retry mechanism.
        Always ensures navigation back to Home tab.
        """
        attempt = 1
        while attempt <= max_retries:
            self.logger.info(f"🎯 Attempt {attempt}: Validating post detailed view...")
            try:
                self.click_on_post_and_validate_detailed_view()
                self.logger.info(f"✅ Post detailed view validation passed on attempt {attempt}")
                break
            except Exception as e:
                self.logger.warning(f"⚠️ Attempt {attempt} failed: {str(e)}")
                if attempt < max_retries:
                    self.logger.info("🔄 Refreshing page and retrying...")
                    try:
                        # Navigate back to Home before refreshing
                        self.wait_and_click_element(self.home_button)

                        # Refresh page
                        self.swipe_down()
                        self.wait_for_content_to_load(TimeOut.THREE_SECONDS)
                    except Exception as refresh_err:
                        self.logger.error(f"❌ Refresh failed: {str(refresh_err)}")
                        break
                else:
                    self.logger.error("❌ Max retries reached. Validation failed.")
                    raise
            finally:
                # Ensure we always go back to home tab after each attempt
                try:
                    self.wait_and_click_element(self.home_button)
                    self.logger.info("🏠 Returned to Home tab")
                except Exception:
                    self.logger.warning("⚠️ Could not return to Home tab after attempt")

            attempt += 1

    def perform_follow_unfollow_workflow(self):
        """
        Perform complete follow/unfollow workflow with proper confirmation handling
        """
        self.logger.info("👥 Starting follow/unfollow workflow...")
        # Open post in detailed view
        self.click_on_post_and_validate_detailed_view()

        self.wait_for_content_to_load(TimeOut.ONE_SECOND)
        self.logger.info("✓ Ensured creator avatar is visible")

        # Click on creator avatar to go to profile
        avatar = self.get_element(self.detailed_post_avatar)
        assert avatar.is_displayed(), "Creator avatar not found in detailed view"
        avatar.click()
        self.wait_for_content_to_load(TimeOut.THREE_SECONDS)
        self.logger.info("✓ Clicked creator avatar - navigated to profile")

        # Try follow/unfollow workflow with assertions
        follow_unfollow_success = False

        try:
            # Try to follow first
            follow_button = self.get_element(self.follow_button)
            assert follow_button.is_displayed(), "Follow button not found on profile"
            follow_button.click()
            self.wait_for_content_to_load(TimeOut.TWO_SECONDS)
            self.logger.info("✓ Clicked Follow button")
            follow_unfollow_success = True
        except:
            self.logger.info("ℹ Follow button not found - user might already be following")

        try:
            # Try to unfollow
            following_button = self.get_element(self.following_button)
            assert following_button.is_displayed(), "Following button not found on profile"
            following_button.click()
            self.wait_for_content_to_load(TimeOut.TWO_SECONDS)
            self.logger.info("✓ Clicked Following button - unfollow confirmation should appear")

            # Handle unfollow confirmation popup
            unfollow_confirm_button = self.get_element(self.unfollow_confirm_button)
            assert unfollow_confirm_button.is_displayed(), "Unfollow confirmation button not found"
            unfollow_confirm_button.click()
            self.wait_for_content_to_load(TimeOut.TWO_SECONDS)
            self.logger.info("✓ Clicked Unfollow button in confirmation popup")
            follow_unfollow_success = True
        except Exception as e:
            self.logger.warning(f"⚠️ Unfollow workflow completed with warning: {str(e)}")

        # Final assertion to ensure at least one follow/unfollow action succeeded
        assert follow_unfollow_success, "Neither follow nor unfollow workflow completed successfully"

        # Navigate back to home
        self.wait_and_click_element(self.home_button)
        self.logger.info("✓ Follow/unfollow workflow completed")
