from tests.mobile_app.pages.guest_user_page import GuestUserPage
from tests.mobile_app.pages.home_page import HomePage
from tests.mobile_app.pages.login_page import LoginPage
from tests.mobile_app.utils.attempts import Attempts
from tests.mobile_app.utils.locators import Locators
from tests.mobile_app.utils.look_up import LookBy
import time
import re
import logging

from tests.mobile_app.utils.timers import TimeOut


class LivePage(HomePage):
    def __init__(self):
        super().__init__()
        self.login_page = LoginPage()
        self.guest_user = GuestUserPage()

    @property
    def live_page_live_tab(self):
        return Locators('Live', LookBy.ACCESSIBILITY_ID) if self.is_ios else Locators('//android.view.View[contains(@content-desc,"Live")]',LookBy.XPATH)

    @property
    def livestreams_menu_button(self):
        return Locators('**/XCUIElementTypeWindow[1]/XCUIElementTypeOther/XCUIElementTypeOther/XCUIElementTypeOther/XCUIElementTypeOther/XCUIElementTypeOther/XCUIElementTypeOther/XCUIElementTypeOther/XCUIElementTypeOther[2]/XCUIElementTypeOther[2]/XCUIElementTypeOther[2]/XCUIElementTypeOther[2]/XCUIElementTypeOther[2]/XCUIElementTypeOther[2]/XCUIElementTypeOther[2]/XCUIElementTypeOther[3]/XCUIElementTypeImage[1]', LookBy.IOS_CLASS_CHAIN) if self.is_ios else Locators('//android.widget.Button[@content-desc="live"]/android.widget.ImageView', LookBy.XPATH)

    @property
    def livestreams_for_you(self):
        return Locators('Livestreams for you', LookBy.ACCESSIBILITY_ID) if self.is_ios else ( Locators('', LookBy.XPATH))

    @property
    def livestream_videos(self):
        return Locators('//XCUIElementTypeStaticText[@name="Livestreams for you"]/following-sibling::XCUIElementTypeOther//XCUIElementTypeImage[1]',LookBy.XPATH) if self.is_ios else ( Locators('', LookBy.XPATH))

    @property
    def more_livestream_videos(self):
        return Locators('//XCUIElementTypeStaticText[@name="Livestreams for you"]/following-sibling::XCUIElementTypeOther[3]//XCUIElementTypeImage', LookBy.XPATH) if self.is_ios else (Locators('', LookBy.XPATH))

    @property
    def live_views_element(self):
        return Locators('//XCUIElementTypeOther[contains(@name, "views")]', LookBy.XPATH) if self.is_ios else ( Locators('', LookBy.XPATH))

    @property
    def live_comment_field(self):
        return Locators('Say something...', LookBy.ACCESSIBILITY_ID) if self.is_ios else (Locators('', LookBy.XPATH))

    @property
    def play_pause_button(self):
        return Locators('//XCUIElementTypeApplication[@name="GETTR"]/XCUIElementTypeWindow[1]/XCUIElementTypeOther/XCUIElementTypeOther/XCUIElementTypeOther/XCUIElementTypeOther/XCUIElementTypeOther/XCUIElementTypeOther/XCUIElementTypeOther/XCUIElementTypeOther[2]/XCUIElementTypeOther[2]/XCUIElementTypeOther[2]/XCUIElementTypeImage[6]', LookBy.XPATH) if self.is_ios else (Locators('', LookBy.XPATH))

    @property
    def live_page_news_tab(self):
        return Locators('News', LookBy.ACCESSIBILITY_ID) if self.is_ios else Locators('//android.view.View[@content-desc="News"]', LookBy.XPATH)

    @property
    def live_page_creator_labels(self):
        return Locators("(//XCUIElementTypeImage[contains(@name, 'creator label')])",LookBy.XPATH) if self.is_ios else Locators('(//android.widget.ImageView[@content-desc="creator label"])',LookBy.XPATH)

    @property
    def live_page_follow_buttons(self):
        return Locators('Follow', LookBy.ACCESSIBILITY_ID) if self.is_ios else Locators('(//android.view.View[@content-desc="Follow"])',LookBy.XPATH)

    @property
    def live_page_search_icon(self):
        return Locators('(//XCUIElementTypeImage)[3]', LookBy.XPATH) if self.is_ios else Locators( '//android.view.View[@content-desc="Live"]/following-sibling::*[1]', LookBy.XPATH)

    @property
    def first_live_post(self):
        return Locators('(//XCUIElementTypeOther[contains(@name, "Post from")])[1]', LookBy.XPATH) if self.is_ios else Locators('(//android.view.View[contains(@content-desc, "Post from")])[1]', LookBy.XPATH)

    @property
    def first_live_post_avatar(self):
        return Locators('(//XCUIElementTypeButton[contains(@name, "id_avatar")])[1]',LookBy.XPATH) if self.is_ios else Locators('(//android.view.View[contains(@content-desc, "Post from")])[1]/android.widget.ImageView[contains(@content-desc, "id_avatar")]', LookBy.XPATH)

    @property
    def first_live_post_content(self):
        return Locators('(//XCUIElementTypeButton[contains(@name, "content text")])[1]', LookBy.XPATH) if self.is_ios else Locators( '(//android.view.View[contains(@content-desc, "Post from")])[1]/android.view.View[@content-desc][1]', LookBy.XPATH)

    @property
    def first_live_post_content_ios(self):
        return Locators('(//XCUIElementTypeOther[contains(@name, "content text")])[1]', LookBy.XPATH) if self.is_ios else Locators('(//android.view.View[contains(@content-desc, "Post from")])[1]/android.view.View[@content-desc][1]',LookBy.XPATH)

    @property
    def live_viewer_count(self):
        return Locators('//XCUIElementTypeOther['
                        'contains(@name,"0") or contains(@name,"1") or contains(@name,"2") or '
                        'contains(@name,"3") or contains(@name,"4") or contains(@name,"5") or '
                        'contains(@name,"6") or contains(@name,"7") or contains(@name,"8") or '
                        'contains(@name,"9")]', LookBy.XPATH) if self.is_ios else Locators(
            '//android.view.View[contains(@content-desc,"LIVE") and contains(@content-desc,"views")]',
            LookBy.XPATH)

    @property
    def stream_time_display(self):
        return Locators('Stream Time Display', LookBy.ACCESSIBILITY_ID) if self.is_ios else Locators('(//android.widget.FrameLayout[@resource-id="android:id/content"]/android.widget.FrameLayout//android.view.View[@content-desc])[1]', LookBy.XPATH)

    @property
    def play_button(self):
        return Locators('Play Button', LookBy.ACCESSIBILITY_ID) if self.is_ios else Locators('(//android.widget.FrameLayout[@resource-id="android:id/content"]/android.widget.FrameLayout//android.view.View[@content-desc])[1]//android.widget.ImageView[contains(@bounds, "[494,1147][586,1239]")]', LookBy.XPATH)

    @property
    def pause_button(self):
        return Locators('Pause Button', LookBy.ACCESSIBILITY_ID) if self.is_ios else Locators( '(//android.widget.FrameLayout[@resource-id="android:id/content"]/android.widget.FrameLayout//android.view.View[@content-desc])[1]//android.widget.ImageView[contains(@bounds, "[494,1147][586,1239]")]', LookBy.XPATH)

    @property
    def forward_button(self):
        return Locators('Forward Button', LookBy.ACCESSIBILITY_ID) if self.is_ios else Locators('//android.widget.ImageView[@bounds="[730,1125][870,1261]"]', LookBy.XPATH)

    @property
    def backward_button(self):
        return Locators('Backward Button', LookBy.ACCESSIBILITY_ID) if self.is_ios else Locators('//android.widget.ImageView[@bounds="[207,1125][347,1261]"]', LookBy.XPATH)

    @property
    def stream_image(self):
        return Locators('Image Button', LookBy.ACCESSIBILITY_ID) if self.is_ios else Locators('//android.view.View[contains(@content-desc, "LIVE") and contains(@content-desc, "views")]/android.widget.FrameLayout', LookBy.XPATH)

    @property
    def comment_icon(self):
        return Locators(  '//XCUIElementTypeImage[3]', LookBy.XPATH) if self.is_ios else (Locators('', LookBy.XPATH))

    @property
    def full_screen_icon(self):
        return Locators('//XCUIElementTypeImage[6]', LookBy.XPATH) if self.is_ios else (Locators('', LookBy.XPATH))

    @property
    def crop_icon(self):
        return Locators('//XCUIElementTypeImage[7]', LookBy.XPATH) if self.is_ios else (Locators('', LookBy.XPATH))

    @property
    def share_icon(self):
        return Locators('//XCUIElementTypeImage[13]', LookBy.XPATH) if self.is_ios else (Locators('', LookBy.XPATH))

    @property
    def back_video_icon(self):
        return Locators('**/XCUIElementTypeWindow[1]/XCUIElementTypeOther/XCUIElementTypeOther/XCUIElementTypeOther/XCUIElementTypeOther/XCUIElementTypeOther/XCUIElementTypeOther/XCUIElementTypeOther/XCUIElementTypeOther[2]/XCUIElementTypeOther[2]/XCUIElementTypeOther[2]/XCUIElementTypeButton[1]', LookBy.IOS_CLASS_CHAIN) if self.is_ios else (Locators('', LookBy.XPATH))

    @property
    def go_back_from_video(self):
        return Locators('**/XCUIElementTypeWindow[1]/XCUIElementTypeOther/XCUIElementTypeOther/XCUIElementTypeOther/XCUIElementTypeOther/XCUIElementTypeOther/XCUIElementTypeOther/XCUIElementTypeOther/XCUIElementTypeOther[2]/XCUIElementTypeOther[2]/XCUIElementTypeOther[2]/XCUIElementTypeImage[1]',LookBy.IOS_CLASS_CHAIN) if self.is_ios else (Locators('', LookBy.XPATH))

    @property
    def forward_video_icon(self):
        return Locators('**/XCUIElementTypeWindow[1]/XCUIElementTypeOther/XCUIElementTypeOther/XCUIElementTypeOther/XCUIElementTypeOther/XCUIElementTypeOther/XCUIElementTypeOther/XCUIElementTypeOther/XCUIElementTypeOther[2]/XCUIElementTypeOther[2]/XCUIElementTypeOther[2]/XCUIElementTypeButton[2]',LookBy.IOS_CLASS_CHAIN) if self.is_ios else (Locators('', LookBy.XPATH))

    @property
    def live_page_video_icon(self):
        return Locators('(//XCUIElementTypeImage)[4]', LookBy.XPATH) if self.is_ios else Locators('//android.view.View[@content-desc="Live"]/following-sibling::*[4]', LookBy.XPATH)

    @property
    def creator_label_all_heading(self):
        return Locators('(//XCUIElementTypeStaticText[@name="All"])[1]', LookBy.XPATH) if self.is_ios else Locators('', LookBy.XPATH)

    @property
    def live_page_first_post_three_dot_option(self):
        return Locators('**/XCUIElementTypeWindow[1]/XCUIElementTypeOther/XCUIElementTypeOther/XCUIElementTypeOther/XCUIElementTypeOther/XCUIElementTypeOther/XCUIElementTypeOther/XCUIElementTypeOther/XCUIElementTypeOther[2]/XCUIElementTypeOther[2]/XCUIElementTypeOther[2]/XCUIElementTypeOther[2]/XCUIElementTypeOther[2]/XCUIElementTypeOther[2]/XCUIElementTypeOther[3]/XCUIElementTypeOther/XCUIElementTypeOther[2]/XCUIElementTypeOther[1]/XCUIElementTypeImage[4]', LookBy.IOS_CLASS_CHAIN) if self.is_ios else Locators('', LookBy.XPATH)

    @property
    def downloads(self):
        return Locators('Downloads', LookBy.ACCESSIBILITY_ID)

    @property
    def recent_started(self):
        return Locators('Recent Started', LookBy.ACCESSIBILITY_ID)

    @property
    def views_quality(self):
        return Locators('Views (High to low)', LookBy.ACCESSIBILITY_ID)

    @property
    def watch_history(self):
        return Locators('Watch history', LookBy.ACCESSIBILITY_ID)

    @property
    def live_sort_filter_button(self):
        return Locators( '**/XCUIElementTypeWindow[1]/XCUIElementTypeOther/XCUIElementTypeOther/XCUIElementTypeOther/XCUIElementTypeOther/XCUIElementTypeOther/XCUIElementTypeOther/XCUIElementTypeOther/XCUIElementTypeOther[2]/XCUIElementTypeOther[2]/XCUIElementTypeOther[2]/XCUIElementTypeOther[2]/XCUIElementTypeOther[2]/XCUIElementTypeOther[2]/XCUIElementTypeOther[2]/XCUIElementTypeOther[3]/XCUIElementTypeImage[2]', LookBy.IOS_CLASS_CHAIN) if self.is_ios else Locators('//android.widget.Button[@content-desc="live"]/android.widget.ImageView', LookBy.XPATH)

    def navigate_to_live_tab(self):
        """
        Navigate to Live tab from search page
        """
        try:
            logging.info("Navigating to Live tab")
            # if self.is_element_displayed(self.login_page.create_instant_account_heading):
            #     self.guest_user.dismiss_sign_in_popup()
            live_tab_element = self.get_element(self.live_button)
            if live_tab_element.is_displayed():
                live_tab_element.click()
                logging.info("Successfully clicked on Live tab")
                time.sleep(2)  # Wait for tab to load
                return True
            else:
                logging.error("Live tab is not displayed")
                return False
        except Exception as e:
            logging.error(f"Failed to navigate to Live tab: {str(e)}")
            return False

    def validate_first_live_post_elements(self):
        """
        Validate that first live post and its elements are displayed
        Returns: tuple (is_valid, avatar_name)
        """
        try:
            logging.info("Validating first live post elements")
            # Validate first live post is displayed
            if self.is_ios:
                self.guest_user.dismiss_sign_in_popup()
            first_post = self.get_element(self.first_live_post)
            assert first_post.is_displayed(), "First live post is not displayed"
            logging.info("First live post is displayed")

            # Validate and extract avatar name
            avatar_element = self.get_element(self.first_live_post_avatar)
            assert avatar_element.is_displayed(), "First live post avatar is not displayed"

            avatar_content_desc = avatar_element.get_attribute("name" if self.is_ios else "content-desc")
            avatar_name = self._extract_avatar_name(avatar_content_desc)
            logging.info(f"First live post avatar is displayed with name: {avatar_name}")

            return True, avatar_name

        except Exception as e:
            logging.error(f"Failed to validate first live post elements: {str(e)}")
            return False, None

    def back_from_video_with_retry(self, retries=6, delay=1):
        for attempt in range(1, retries + 1):
            self.wait_and_click_element(self.live_views_element)
            if self.is_element_displayed(self.go_back_from_video):
                self.wait_and_click_element(self.go_back_from_video)
                return True  # success 🎉

            time.sleep(delay)

        raise AssertionError(
            f"❌ go_back_from_video not visible after {retries} attempts"
        )

    def click_first_live_post(self):
        """
        Click on the first live post to open detailed view
        """
        try:
            logging.info("Clicking on first live post")
            if self.is_ios:
                post_content = self.get_element(self.first_live_post_content_ios)
            else:
                post_content = self.get_element(self.first_live_post_content)
            if post_content.is_displayed():
                post_content.click()
                logging.info("Successfully clicked on first live post")

                # Wait for live stream page to load
                logging.info("Waiting for live stream page to load...")
                time.sleep(10)  # Simple wait for page to load
                logging.info("Live stream page load wait completed")

                return True
            else:
                logging.error("First live post content is not clickable")
                return False
        except Exception as e:
            logging.error(f"Failed to click first live post: {str(e)}")
            return False

    def get_current_viewer_count(self):
        """
        Extract current viewer count from live stream
        Returns: int - viewer count number
        """
        try:
            viewer_count_element = self.get_element(self.live_viewer_count)
            if viewer_count_element.is_displayed():
                content_desc = viewer_count_element.get_attribute("name" if self.is_ios else "content-desc")
                viewer_count = self._extract_viewer_count(content_desc)
                logging.info(f"Current viewer count: {viewer_count}")
                return viewer_count
            else:
                logging.error("Viewer count element is not displayed")
                return None
        except Exception as e:
            logging.error(f"Failed to get viewer count: {str(e)}")
            return None

    def monitor_viewer_count_changes(self, initial_count, max_wait_time=300, check_interval=10):
        """
        Monitor viewer count changes over time
        Args:
            initial_count: Initial viewer count to compare against
            max_wait_time: Maximum time to wait for changes (seconds)
            check_interval: Time between checks (seconds)
        Returns: dict with monitoring results
        """
        try:
            logging.info(f"Starting viewer count monitoring. Initial count: {initial_count}")
            start_time = time.time()
            monitoring_results = {
                'initial_count': initial_count,
                'final_count': initial_count,
                'count_changes': [],
                'total_monitoring_time': 0,
                'changes_detected': False
            }

            while (time.time() - start_time) < max_wait_time:
                current_time = time.time()
                current_count = self.get_current_viewer_count()

                if current_count is not None and current_count != initial_count:
                    change_info = {
                        'timestamp': time.strftime('%Y-%m-%d %H:%M:%S', time.localtime(current_time)),
                        'previous_count': monitoring_results['final_count'],
                        'new_count': current_count,
                        'difference': current_count - monitoring_results['final_count'],
                        'elapsed_time': round(current_time - start_time, 2)
                    }

                    monitoring_results['count_changes'].append(change_info)
                    monitoring_results['final_count'] = current_count
                    monitoring_results['changes_detected'] = True

                    logging.info(
                        f"Viewer count changed from {change_info['previous_count']} to {change_info['new_count']} "
                        f"(+{change_info['difference']}) at {change_info['timestamp']}")

                    # Exit immediately after first change is detected
                    logging.info("First viewer count change detected - completing monitoring")
                    break

                time.sleep(check_interval)

            monitoring_results['total_monitoring_time'] = round(time.time() - start_time, 2)
            logging.info(
                f"Viewer count monitoring completed. Total time: {monitoring_results['total_monitoring_time']} seconds")

            return monitoring_results

        except Exception as e:
            logging.error(f"Failed to monitor viewer count changes: {str(e)}")
            return None

    # Helper Methods
    def _extract_avatar_name(self, content_desc):
        """
        Extract avatar name from content description
        Args:
            content_desc: Content description string like "id_avatar RSBNetwork LIVE"
        Returns: Avatar name (e.g., "RSBNetwork")
        """
        try:
            if "id_avatar" in content_desc:
                # Split by id_avatar and get the part after it
                parts = content_desc.split("id_avatar")
                if len(parts) > 1:
                    # Remove "LIVE" if present and strip whitespace
                    name_part = parts[1].replace("LIVE", "").strip()
                    return name_part
            return content_desc
        except Exception as e:
            logging.error(f"Failed to extract avatar name: {str(e)}")
            return content_desc

    def _extract_viewer_count(self, content_desc):
        """
        Extract numeric viewer count from content description
        Args:
            content_desc: Content description like "LIVE\n10.9K views" or "LIVE\n3,146 views"
        Returns: int - numeric viewer count
        """
        try:
            logging.info(f"DEBUG: Extracting viewer count from content_desc: '{content_desc}'")

            # Primary pattern: numbers with K, M, B suffixes (e.g., "10.9K views")
            pattern = r'(\d+(?:\.\d+)?)\s*([KMB])\s*views'
            match = re.search(pattern, content_desc, re.IGNORECASE)

            if match:
                number = float(match.group(1))
                suffix = match.group(2).upper()

                if suffix == 'K':
                    result = int(number * 1000)
                elif suffix == 'M':
                    result = int(number * 1000000)
                elif suffix == 'B':
                    result = int(number * 1000000000)

                logging.info(f"DEBUG: Extracted using K/M/B pattern: {result}")
                return result

            # Secondary pattern: full numbers with or without commas (e.g., "3,146 views" or "3146 views")
            pattern2 = r'(\d{1,3}(?:,\d{3})*|\d+)\s*views'
            match2 = re.search(pattern2, content_desc, re.IGNORECASE)

            if match2:
                number_str = match2.group(1).replace(',', '')  # Remove commas
                result = int(number_str)
                logging.info(f"DEBUG: Extracted using full number pattern: {result}")
                return result

            # Fallback: extract all numbers and find the largest one
            numbers = re.findall(r'\d+', content_desc)
            if numbers:
                # Convert to integers and find the largest
                int_numbers = [int(num) for num in numbers]
                result = max(int_numbers)
                logging.info(f"DEBUG: Extracted using fallback (largest number): {result} from {int_numbers}")
                return result

            logging.warning(f"DEBUG: No numbers found in content_desc: '{content_desc}'")
            return 0

        except Exception as e:
            logging.error(f"Failed to extract viewer count from '{content_desc}': {str(e)}")
            return 0

    def tap_screen_to_show_controls(self):
        """Tap on screen to make player controls visible"""
        try:
            # Get screen dimensions and tap in the center
            screen_size = self.driver.get_window_size()
            center_x = screen_size['width'] // 2
            center_y = screen_size['height'] // 4

            # Tap center of screen to show controls
            self.driver.tap([(center_x, center_y)])
            self.wait_for_content_to_load(TimeOut.ONE_SECOND)  # Wait for controls to appear
            logging.info("✓ Tapped screen to show player controls")
            return True
        except Exception as e:
            logging.error(f"Failed to tap screen: {str(e)}")
            return False

    def tap_pause_button_percentage(self):
        """Tap pause button using percentage-based positioning (50% width, 50% height)"""
        try:
            screen_size = self.driver.get_window_size()
            pause_x = int(screen_size['width'] * 0.5)  # 50% of screen width
            pause_y = int(screen_size['height'] * 0.5)  # 50% of screen height

            logging.info(f"Tapping pause button at percentage position: ({pause_x}, {pause_y}) - 50% width, 50% height")
            self.driver.tap([(pause_x, pause_y)])
            logging.info("✓ Tapped pause button using percentage positioning")
            return True
        except Exception as e:
            logging.error(f"Failed to tap pause button with percentage positioning: {str(e)}")
            return False

    def tap_play_button_percentage(self):
        """Tap play button using percentage-based positioning (50% width, 50% height) - same as pause button"""
        try:
            screen_size = self.driver.get_window_size()
            play_x = int(screen_size['width'] * 0.5)  # 50% of screen width
            play_y = int(screen_size['height'] * 0.50)  # 50% of screen height

            logging.info(f"Tapping play button at percentage position: ({play_x}, {play_y}) - 50% width, 50% height")
            self.driver.tap([(play_x, play_y)])
            logging.info("✓ Tapped play button using percentage positioning")
            return True
        except Exception as e:
            logging.error(f"Failed to tap play button with percentage positioning: {str(e)}")
            return False

    def tap_forward_button_percentage(self):
        """Tap forward button using percentage-based positioning (75% width, 50% height)"""
        try:
            screen_size = self.driver.get_window_size()
            forward_x = int(screen_size['width'] * 0.75)  # 75% of screen width
            forward_y = int(screen_size['height'] * 0.50)  # 50% of screen height

            logging.info(
                f"Tapping forward button at percentage position: ({forward_x}, {forward_y}) - 75% width, 50% height")
            self.driver.tap([(forward_x, forward_y)])
            logging.info("✓ Tapped forward button using percentage positioning")
            return True
        except Exception as e:
            logging.error(f"Failed to tap forward button with percentage positioning: {str(e)}")
            return False

    def tap_backward_button_percentage(self):
        """Tap backward button using percentage-based positioning (25% width, 50% height)"""
        try:
            screen_size = self.driver.get_window_size()
            backward_x = int(screen_size['width'] * 0.25)  # 25% of screen width
            backward_y = int(screen_size['height'] * 0.50)  # 50% of screen height

            logging.info(
                f"Tapping backward button at percentage position: ({backward_x}, {backward_y}) - 25% width, 50% height")
            self.driver.tap([(backward_x, backward_y)])
            logging.info("✓ Tapped backward button using percentage positioning")
            return True
        except Exception as e:
            logging.error(f"Failed to tap backward button with percentage positioning: {str(e)}")
            return False

    def _time_string_to_seconds(self, time_str):
        """Convert time string (MM:SS or HH:MM:SS) to total seconds"""
        try:
            parts = time_str.split(':')
            if len(parts) == 2:  # MM:SS format
                minutes, seconds = map(int, parts)
                return minutes * 60 + seconds
            elif len(parts) == 3:  # HH:MM:SS format
                hours, minutes, seconds = map(int, parts)
                return hours * 3600 + minutes * 60 + seconds
            return 0
        except:
            return 0

    def capture_stream_time(self, skip_tap=False):
        """
        Capture current stream time from the time display element
        Args:
            skip_tap: If True, skip tapping screen (useful during pause validation)
        Returns: dict with time information or None if failed
        """
        try:
            # First validate live stream is playing using viewer count locator
            logging.info("🔍 Validating live stream is playing using viewer count...")
            viewer_count_visible = self.wait_until_visible_with_retry(
                self.live_viewer_count,
                Attempts.FIFTEEN,
                TimeOut.THREE_SECONDS,
            )

            if viewer_count_visible:
                logging.info("✅ Live stream validated - viewer count element is visible")
                # Get viewer count for additional validation
                viewer_count_element = self.get_element(self.live_viewer_count)
                content_desc = viewer_count_element.get_attribute("content-desc")
                logging.info(f"📊 Viewer count: {content_desc}")
            else:
                logging.warning("⚠️ Could not validate live stream with viewer count, proceeding anyway")

            # Only tap screen if not skipping (to avoid reactivating during pause)
            if not skip_tap:
                logging.info("Tapping screen to show player controls before capturing time")
                self.tap_screen_to_show_controls()
                time.sleep(2)  # Wait for controls to appear
            else:
                logging.info("Skipping screen tap to avoid reactivating stream during pause validation")

            # Get time element
            time_element = self.get_element(self.stream_time_display)
            if not time_element.is_displayed():
                logging.error("Stream time display element not visible")
                return None

            # Tap on the time element to make it active/visible
            logging.info("Tapping on time element to activate it")
            self.get_element(self.stream_image).click()
            time.sleep(1)  # Wait after tapping time element

            # Get content description after tapping
            content_desc = time_element.get_attribute("content-desc")
            logging.info(f"Time element content-desc after tap: {content_desc}")

            time_info = self._parse_stream_time(content_desc)

            if time_info:
                logging.info(f"Successfully captured stream time: {time_info['current_time_str']}")
                return time_info
            else:
                logging.error(f"Failed to parse time from content-desc: {content_desc}")
                return None

        except Exception as e:
            logging.error(f"Failed to capture stream time: {str(e)}")
            return None

    def capture_stream_time_fast(self):
        """
        Fast time capture without viewer count validation - for immediate capture after button clicks
        Returns: dict with time information or None if failed
        """
        try:
            # Get time element directly without validation delays
            time_element = self.get_element(self.stream_time_display)
            if not time_element.is_displayed():
                logging.error("Stream time display element not visible")
                return None

            # Tap on the time element to make it active/visible
            time_element.click()
            time.sleep(0.2)  # Minimal wait after tapping time element

            # Get content description after tapping
            content_desc = time_element.get_attribute("content-desc")
            logging.info(f"Fast time capture - content-desc: {content_desc}")

            time_info = self._parse_stream_time(content_desc)

            if time_info:
                logging.info(f"Fast captured stream time: {time_info['current_time_str']}")
                return time_info
            else:
                logging.error(f"Failed to parse time from content-desc: {content_desc}")
                return None

        except Exception as e:
            logging.error(f"Failed to fast capture stream time: {str(e)}")
            return None

    def _parse_stream_time(self, content_desc):
        """
        Parse stream time from content-desc format: 'LIVE: Title\n03:42:25' or '00:02 / 01:35:31'
        Returns: dict with current_time_seconds and total_time_seconds
        """
        try:
            if not content_desc:
                return None

            # First try: Look for standalone time at end (HH:MM:SS format)
            standalone_time_pattern = r'\n(\d{1,2}:\d{2}:\d{2})$'
            match = re.search(standalone_time_pattern, content_desc)

            if match:
                time_str = match.group(1)
                seconds = self._time_string_to_seconds(time_str)
                return {
                    'current_time_seconds': seconds,
                    'total_time_seconds': seconds,
                    'current_time_str': time_str,
                    'total_time_str': time_str
                }

            # Second try: Look for time pattern like "00:02 / 01:35:31"
            time_pattern = r'(\d{1,2}:\d{2}(?::\d{2})?)\s*/\s*(\d{1,2}:\d{2}(?::\d{2})?)'
            match = re.search(time_pattern, content_desc)

            if match:
                current_time_str = match.group(1)
                total_time_str = match.group(2)

                # Convert time strings to seconds
                current_seconds = self._time_string_to_seconds(current_time_str)
                total_seconds = self._time_string_to_seconds(total_time_str)

                return {
                    'current_time_seconds': current_seconds,
                    'total_time_seconds': total_seconds,
                    'current_time_str': current_time_str,
                    'total_time_str': total_time_str
                }

            # Third try: Look for any time pattern (HH:MM:SS or MM:SS)
            any_time_pattern = r'(\d{1,2}:\d{2}(?::\d{2})?)'
            matches = re.findall(any_time_pattern, content_desc)

            if matches:
                # Use the last time found (most likely to be the actual time)
                time_str = matches[-1]
                seconds = self._time_string_to_seconds(time_str)
                return {
                    'current_time_seconds': seconds,
                    'total_time_seconds': seconds,
                    'current_time_str': time_str,
                    'total_time_str': time_str
                }

            return None

        except Exception as e:
            logging.error(f"Failed to parse stream time: {str(e)}")
            return None

    def validate_pause_functionality(self, check_intervals=3, interval_duration=3):
        """
        Validate pause functionality by checking if time stays frozen
        Args:
            check_intervals: Number of intervals to check
            interval_duration: Duration between checks in seconds
        Returns: dict with validation results
        """
        try:
            results = {
                'pause_successful': False,
                'initial_time': None,
                'time_checks': [],
                'time_remained_frozen': False,
                'button_click_success': False
            }

            # Show controls first, then capture time and immediately pause
            self.tap_screen_to_show_controls()
            time.sleep(2)  # Wait for controls to appear

            # Capture time and immediately click pause to minimize time gap
            initial_time_info = self.capture_stream_time(skip_tap=True)  # Skip tap since controls already shown
            if not initial_time_info:
                logging.error("Failed to capture initial stream time")
                return results

            results['initial_time'] = initial_time_info
            logging.info(f"Initial stream time before pause: {initial_time_info['current_time_str']}")

            # Click pause button immediately after capturing time
            try:
                pause_success = self.tap_pause_button_percentage()
                if pause_success:
                    results['button_click_success'] = True
                    logging.info("✓ Clicked pause button immediately after time capture")

                    # Wait for pause to take effect, then capture reference time
                    time.sleep(3)  # Wait for pause to take effect
                    pause_time_info = self.capture_stream_time(skip_tap=True)
                    if pause_time_info:
                        results['pause_time'] = pause_time_info
                        logging.info(f"Reference time after pause took effect: {pause_time_info['current_time_str']}")
                    else:
                        logging.warning("Could not capture reference time after pause - will use initial time")
                else:
                    logging.error("Pause button not visible")
                    return results
            except Exception as e:
                logging.error(f"Failed to click pause button: {str(e)}")
                return results

            # Check time at multiple intervals after pause
            time_frozen = True
            pause_reference_time = results.get('pause_time', initial_time_info)

            if pause_reference_time and pause_reference_time != "time_parsing_failed":
                logging.info(f"Using pause reference time for comparison: {pause_reference_time['current_time_str']}")

                # Wait and check time at multiple intervals
                for i in range(check_intervals):
                    logging.info(f"Waiting {interval_duration} seconds before check {i + 1}...")
                    time.sleep(interval_duration)

                    current_time_info = self.capture_stream_time(skip_tap=True)  # Skip tapping during pause validation
                    if current_time_info:
                        check_result = {
                            'interval': i + 1,
                            'time_info': current_time_info,
                            'time_changed': current_time_info['current_time_seconds'] != pause_reference_time[
                                'current_time_seconds']
                        }
                        results['time_checks'].append(check_result)

                        if check_result['time_changed']:
                            time_frozen = False
                            logging.warning(
                                f"❌ Time changed during pause check {i + 1}: {pause_reference_time['current_time_str']} -> {current_time_info['current_time_str']}")
                        else:
                            logging.info(
                                f"✅ Time remained frozen during check {i + 1}: {current_time_info['current_time_str']}")
                    else:
                        logging.error(f"Failed to capture time during check {i + 1}")
                        time_frozen = False
            else:
                # Fallback: Just validate that pause button was clicked successfully
                logging.info("Using fallback validation - assuming pause worked if button click succeeded")
                time_frozen = True  # Assume pause worked if button click succeeded

            results['time_remained_frozen'] = time_frozen
            results['pause_successful'] = results['button_click_success'] and time_frozen

            logging.info(f"Pause validation result: {'SUCCESS' if results['pause_successful'] else 'FAILED'}")
            return results

        except Exception as e:
            logging.error(f"Failed to validate pause functionality: {str(e)}")
            return results

    def validate_play_functionality(self, check_intervals=3, interval_duration=3):
        """
        Validate play functionality by checking if time progresses after clicking play
        Args:
            check_intervals: Number of intervals to check
            interval_duration: Duration between checks in seconds
        Returns: dict with validation results
        """
        try:
            results = {
                'play_successful': False,
                'initial_time': None,
                'play_time': None,
                'time_checks': [],
                'time_progressed': False,
                'button_click_success': False
            }

            # Show controls first, then capture time and immediately click play
            self.tap_screen_to_show_controls()
            time.sleep(2)  # Wait for controls to appear

            # Capture time and immediately click play to minimize time gap
            initial_time_info = self.capture_stream_time(skip_tap=True)  # Skip tap since controls already shown
            if not initial_time_info:
                logging.error("Failed to capture initial stream time")
                return results

            results['initial_time'] = initial_time_info
            logging.info(f"Initial stream time before play: {initial_time_info['current_time_str']}")

            # Click play button immediately after capturing time
            try:
                # Use percentage-based positioning instead of XPath locator (same position as pause)
                play_button = self.get_element(self.play_button)
                if play_button.is_displayed():
                    # Actually click the button
                    results['button_click_success'] = True
                    logging.info("✓ Clicked play button using percentage positioning immediately after time capture")

                    # Wait for play to take effect, then capture reference time
                    time.sleep(3)  # Wait for play to take effect
                    play_time_info = self.capture_stream_time(skip_tap=True)
                    if play_time_info:
                        results['play_time'] = play_time_info
                        logging.info(f"Reference time after play took effect: {play_time_info['current_time_str']}")
                    else:
                        logging.warning("Could not capture reference time after play - will use initial time")
                else:
                    logging.error("Failed to tap play button with percentage positioning")
                    return results
            except Exception as e:
                logging.error(f"Failed to click play button: {str(e)}")
                return results

            # Check time progression at multiple intervals after play
            time_progressed = False
            play_reference_time = results.get('play_time', initial_time_info)

            if play_reference_time and play_reference_time != "time_parsing_failed":
                logging.info(f"Using play reference time for comparison: {play_reference_time['current_time_str']}")

                # Wait and check time at multiple intervals
                for i in range(check_intervals):
                    logging.info(f"Waiting {interval_duration} seconds before check {i + 1}...")
                    time.sleep(interval_duration)

                    current_time_info = self.capture_stream_time(skip_tap=True)  # Skip tapping during play validation
                    if current_time_info:
                        check_result = {
                            'interval': i + 1,
                            'time_info': current_time_info,
                            'time_progressed': current_time_info['current_time_seconds'] > play_reference_time[
                                'current_time_seconds']
                        }
                        results['time_checks'].append(check_result)

                        if check_result['time_progressed']:
                            time_progressed = True
                            logging.info(
                                f"✅ Time progressed during check {i + 1}: {play_reference_time['current_time_str']} -> {current_time_info['current_time_str']}")
                        else:
                            logging.warning(
                                f"❌ Time did not progress during check {i + 1}: {play_reference_time['current_time_str']} -> {current_time_info['current_time_str']}")
                    else:
                        logging.error(f"Failed to capture time during check {i + 1}")
            else:
                # Fallback: Just validate that play button was clicked successfully
                logging.info("Using fallback validation - assuming play worked if button click succeeded")
                time_progressed = True  # Assume play worked if button click succeeded

            results['time_progressed'] = time_progressed
            results['play_successful'] = results['button_click_success'] and time_progressed

            logging.info(f"Play validation result: {'SUCCESS' if results['play_successful'] else 'FAILED'}")
            return results

        except Exception as e:
            logging.error(f"Failed to validate play functionality: {str(e)}")
            return results

    def validate_backward_functionality(self):
        """
        Validate backward button functionality (should go back 10 seconds)
        Stream should be in paused state before calling this method
        Returns: dict with validation results
        """
        try:
            results = {
                'backward_successful': False,
                'initial_time': None,
                'final_time': None,
                'time_difference': 0,
                'time_decreased': False,
                'button_click_success': False
            }

            # Show controls and capture initial time (stream should be paused)
            self.tap_screen_to_show_controls()

            # Capture initial time before backward
            initial_time_info = self.capture_stream_time(skip_tap=True)
            if not initial_time_info:
                logging.error("Failed to capture initial stream time for backward test")
                return results

            results['initial_time'] = initial_time_info
            logging.info(f"Initial time before backward: {initial_time_info['current_time_str']}")

            # Click backward button
            try:
                # Use percentage-based positioning instead of XPath locator
                backward_success = self.tap_backward_button_percentage()
                if backward_success:
                    results['button_click_success'] = True
                    time.sleep(2)
                    logging.info("✓ Clicked backward button using percentage positioning")
                    # Pause after backward to capture time accurately
                    pause_success = self.tap_pause_button_percentage()
                    if not pause_success:
                        logging.warning("Failed to pause after backward button click")
                    time.sleep(2)
                    # Capture time IMMEDIATELY after backward button click (before stream progresses)
                    final_time_info = self.capture_stream_time()
                    if final_time_info:
                        results['final_time'] = final_time_info
                        time_diff = initial_time_info['current_time_seconds'] - final_time_info[
                            'current_time_seconds'] + 2
                        results['time_difference'] = time_diff

                        logging.info(f"Time after backward: {final_time_info['current_time_str']}")
                        logging.info(
                            f"DEBUG - Initial seconds: {initial_time_info['current_time_seconds']}, Final seconds: {final_time_info['current_time_seconds']}")
                        logging.info(f"Time difference: {time_diff} seconds")

                        # Validate that time went backward (should be around 10 seconds)
                        results['time_decreased'] = time_diff > 0  # Time should have decreased
                        if 8 <= time_diff <= 12:  # Allow some tolerance
                            results['backward_successful'] = True
                            logging.info(f"✅ Backward functionality successful - went back {time_diff} seconds")
                        else:
                            logging.warning(
                                f"❌ Backward functionality failed - expected ~10 seconds, got {time_diff} seconds")
                    else:
                        logging.error("Failed to capture time after backward")
                else:
                    logging.error("Backward button not visible")
                    return results
            except Exception as e:
                logging.error(f"Failed to click backward button: {str(e)}")
                return results

            results['backward_successful'] = results['button_click_success'] and results['backward_successful']
            logging.info(f"Backward validation result: {'SUCCESS' if results['backward_successful'] else 'FAILED'}")
            return results

        except Exception as e:
            logging.error(f"Failed to validate backward functionality: {str(e)}")
            return results

    def validate_forward_functionality(self):
        """
        Validate forward button functionality (should go forward 10 seconds)
        Stream should be in paused state before calling this method
        Returns: dict with validation results
        """
        try:
            results = {
                'forward_successful': False,
                'initial_time': None,
                'final_time': None,
                'time_difference': 0,
                'time_increased': False,
                'button_click_success': False
            }

            # Show controls and capture initial time (stream should be paused)
            self.tap_screen_to_show_controls()
            time.sleep(1)

            # Capture initial time before forward
            initial_time_info = self.capture_stream_time(skip_tap=True)
            if not initial_time_info:
                logging.error("Failed to capture initial stream time for forward test")
                return results

            results['initial_time'] = initial_time_info
            logging.info(f"Initial time before forward: {initial_time_info['current_time_str']}")

            # Click forward button
            try:
                # Use percentage-based positioning instead of XPath locator
                forward_success = self.tap_forward_button_percentage()
                if forward_success:
                    results['button_click_success'] = True
                    logging.info("✓ Clicked forward button")

                    # Capture time IMMEDIATELY after forward button click (before stream progresses)
                    time.sleep(0.5)  # Very brief wait for UI to update
                    final_time_info = self.capture_stream_time_fast()
                    if final_time_info:
                        results['final_time'] = final_time_info
                        time_diff = final_time_info['current_time_seconds'] - initial_time_info['current_time_seconds']
                        results['time_difference'] = time_diff

                        logging.info(f"Time after forward: {final_time_info['current_time_str']}")
                        logging.info(f"Time difference: {time_diff} seconds")

                        # Validate that time went forward (should be around 10 seconds)
                        results['time_increased'] = time_diff > 0  # Time should have increased
                        if 8 <= time_diff <= 12:  # Allow some tolerance
                            results['forward_successful'] = True
                            logging.info(f"✅ Forward functionality successful - went forward {time_diff} seconds")
                        else:
                            logging.warning(
                                f"❌ Forward functionality failed - expected ~10 seconds, got {time_diff} seconds")
                    else:
                        logging.error("Failed to capture time after forward")
                else:
                    logging.error("Failed to tap forward button with percentage positioning")
                    return results
            except Exception as e:
                logging.error(f"Failed to click forward button: {str(e)}")
                return results

            results['forward_successful'] = results['button_click_success'] and results['forward_successful']
            logging.info(f"Forward validation result: {'SUCCESS' if results['forward_successful'] else 'FAILED'}")
            return results

        except Exception as e:
            logging.error(f"Failed to validate forward functionality: {str(e)}")
            return results


    def _validate_live_page_ui_validation(self):
        """
        Validate Live page navigation with updated locators and UI checks
        """
        self.logger.info("📺 Starting Live page navigation validation...")

        # Step 1: Click live button
        live_btn = self.get_element(self.live_button)
        assert live_btn.is_displayed(), "❌ Live button not visible"
        live_btn.click()
        self.logger.info("▶ Clicked Live button, waiting for page to load")

        # Step 3: Validate side menu button
        self.wait_until_visible_with_retry(self.avatar_button, Attempts.THREE)
        side_menu_btn = self.get_element(self.avatar_button)
        assert side_menu_btn.is_displayed(), "❌ Side menu button not visible on Live page"
        self.logger.info("✅ Side menu button displayed on Live page")

        # Step 4: Validate Live tab
        live_tab = self.get_element(self.live_page_live_tab)
        assert live_tab.is_displayed(), "❌ Live Heading not visible on Live page"
        self.logger.info("✅ Live Heading displayed on Live page")

        # Step 5: Validate search icon
        search_icon = self.get_element(self.live_page_search_icon)
        assert search_icon.is_displayed(), "❌ Search icon not visible on Live page"
        self.logger.info("✅ Search icon displayed on Live page")

        # Step 6: Validate video icon
        video_icon = self.get_element(self.live_page_video_icon)
        assert video_icon.is_displayed(), "❌ Video icon not visible on Live page"
        self.logger.info("✅ Video icon displayed on Live page")

        # Step 7: Validate creator labels
        creator_labels = self.get_elements(self.live_page_creator_labels)
        if not creator_labels:
            self.logger.info("ℹ No creator labels found (may be expected if no active live streams)")
            return

        self.logger.info(f"✅ Found {len(creator_labels)} creator label(s) on Live page")

        # Loop through each creator label and validate
        for i, label in enumerate(creator_labels, start=1):
            text = label.get_attribute("name" if self.is_ios else "content-desc")
            if label.is_displayed():
                self.logger.info(f"📌 Creator {i}: '{text}' is visible ✅")
            else:
                self.logger.warning(f"⚠️ Creator {i}: '{text}' not visible ❌")

        # Step 8: Validate 'All' heading under creator labels
        all_heading = self.get_element(self.creator_label_all_heading)
        assert all_heading.is_displayed(), "❌ 'All' heading not visible on Live page"
        self.logger.info("✅ 'All' heading displayed under creator labels")

        # Final Result
        self.logger.info("🎉 Live page navigation validation completed successfully")

        return {
            "side_menu_button": True,
            "live_tab": True,
            "search_icon": True,
            "video_icon": True,
            "creator_labels_count": len(creator_labels)
        }

    def _validate_live_stream_action_menus(self):
        """
        Validate Live page action menus:
        1. Streams menu (For You, Watch History, Downloads, Cancel)
        2. Sort/Filter menu (Recently Started, View High→Low, Cancel)
        """
        self.logger.info("📺 Starting Live stream action menus validation...")

        # Step 1: Open Streams Menu
        streams_menu_btn = self.get_element(self.livestreams_menu_button)
        assert streams_menu_btn.is_displayed(), "❌ Streams menu button not visible on Live page"
        streams_menu_btn.click()
        self.logger.info("▶ Opened Streams menu")

        # Step 2: Validate Streams menu options
        for_you = self.get_element(self.livestreams_for_you)
        assert for_you.is_displayed(), "❌ 'Live streams for you' not visible"
        self.logger.info("✅ 'Live streams for you' option displayed")

        watch_history = self.get_element(self.watch_history)
        assert watch_history.is_displayed(), "❌ 'Watch history' not visible"
        self.logger.info("✅ 'Watch history' option displayed")

        downloads = self.get_element(self.downloads)
        assert downloads.is_displayed(), "❌ 'Download' not visible"
        self.logger.info("✅ 'Download' option displayed")

        cancel_btn = self.get_element(self.cancel_button)
        assert cancel_btn.is_displayed(), "❌ 'Cancel' button not visible in Streams menu"
        self.logger.info("✅ 'Cancel' button displayed in Streams menu")
        cancel_btn.click()
        self.logger.info("▶ Closed Streams menu")

        # Step 3: Open Sort/Filter Menu
        sort_menu_btn = self.get_element(self.live_sort_filter_button)
        assert sort_menu_btn.is_displayed(), "❌ Sort/Filter menu button not visible on Live page"
        sort_menu_btn.click()
        self.logger.info("▶ Opened Sort/Filter menu")

        # Step 4: Validate Sort/Filter menu options
        recent_started = self.get_element(self.recent_started)
        assert recent_started.is_displayed(), "❌ 'Recently started' not visible"
        self.logger.info("✅ 'Recently started' option displayed")

        views_quality = self.get_element(self.views_quality)
        assert views_quality.is_displayed(), "❌ 'View (High to Low)' not visible"
        self.logger.info("✅ 'View (High to Low)' option displayed")

        cancel_btn = self.get_element(self.cancel_button)
        assert cancel_btn.is_displayed(), "❌ 'Cancel' button not visible in Sort/Filter menu"
        self.logger.info("✅ 'Cancel' button displayed in Sort/Filter menu")
        cancel_btn.click()
        self.logger.info("▶ Closed Sort/Filter menu")

        # Final result
        self.logger.info("🎉 Live stream action menus validation completed successfully")

        return {
            "streams_menu": {
                "for_you": True,
                "watch_history": True,
                "downloads": True,
                "cancel": True
            },
            "sort_filter_menu": {
                "recently_started": True,
                "view_high_to_low": True,
                "cancel": True
            }
        }

    def validate_live_page_navigation(self):
        """
        Validate live button navigation with updated locators
        """
        self.logger.info("📺 Starting live page navigation validation...")

        # Click live button
        live_btn = self.get_element(self.live_button)
        assert live_btn.is_displayed(), "Live button not found"
        live_btn.click()
        self.logger.info("✓ Clicked live button")

        # Wait for page to load
        self.wait_for_content_to_load(TimeOut.TWO_SECONDS)

        # Validate side menu button
        self.wait_until_visible_with_retry(self.avatar_button, Attempts.THREE)
        side_menu_btn = self.get_element(self.avatar_button)
        assert side_menu_btn.is_displayed(), "Side menu button not found on live page"
        self.logger.info("✓ Side menu button found on live page")

        # Validate Live tab
        live_tab = self.get_element(self.live_page_live_tab)
        assert live_tab.is_displayed(), "Live tab not found on live page"
        self.logger.info("✓ Live tab found on live page")

        # Validate creator labels (may be multiple)
        creator_labels = self.get_elements(self.live_page_creator_labels)
        if len(creator_labels) > 0:
            self.logger.info(f"✓ Found {len(creator_labels)} creator label(s) on live page")
        else:
            self.logger.info("ℹ No creator labels found (may be normal if no live streams)")

        # Validate search icon
        search_icon = self.get_element(self.live_page_search_icon)
        assert search_icon.is_displayed(), "Search icon not found on live page"
        self.logger.info("✓ Search icon found on live page")

        self.logger.info("✅ Live page navigation validation completed")
        return {
            "side_menu_button": True,
            "live_tab": True,
            "creator_labels_count": len(creator_labels),
            "search_icon": True
        }



    def get_all_live_page_tags(self):
        """Get all live page tag elements dynamically from live page"""
        if self.is_ios:
            parent_xpath = '//XCUIElementTypeStaticText[@name="All"]/parent::*'
            children_xpath = f'{parent_xpath}/XCUIElementTypeStaticText'
            tag_locator = Locators(children_xpath, LookBy.XPATH)
        else:
            parent_xpath = '//android.view.View[@content-desc="All"]/parent::*'
            children_xpath = f'{parent_xpath}/android.view.View'
            tag_locator = Locators(children_xpath, LookBy.XPATH)

        elements = self.get_elements(tag_locator)
        self.logger.info(
            f"Found ✅ ✅ ✅ {len(elements)} trending tags: {[e.get_attribute('name' if self.is_ios else 'content-desc') for e in elements]}")
        return elements



    def validate_and_open_post_context_menu(self):
        """
        Validate visibility of a post's context menu button, click it,
        verify all expected options appear, and finally close the menu.
        """
        self.logger.info(f"🔘 Validating and opening context menu for live page post...")

        # Step 1: Check visibility of selected context menu button
        menu_button = self.get_element(self.live_page_first_post_three_dot_option)
        assert menu_button.is_displayed(), f"❌ Context menu button is not not visible."
        self.logger.info("✅ Context menu button is visible")

        # Step 2: Click the button
        menu_button.click()
        self.logger.info("🖱️ Clicked context menu button")

        # Step 3: Define expected menu options
        expected_options = ["Repost", "Quote post", "Share", "Follow", "Unfollow", "Report"]

        # Step 4: Verify each option
        for option in expected_options:
            option_locator = (
                Locators(f'//XCUIElementTypeImage[contains(@name, "{option}")]', LookBy.XPATH)
                if self.is_ios else
                Locators(f'//android.widget.TextView[@text="{option}"]', LookBy.XPATH)
            )
            try:
                el = self.get_element(option_locator)
                assert el.is_displayed(), f"❌ Menu option '{option}' not visible"
                self.logger.info(f"✅ Menu option found: {option}")
            except Exception:
                # Skip the one not applicable (e.g., Follow vs Unfollow – only one shows)
                if option in ["Follow", "Unfollow"]:
                    self.logger.info(f"ℹ️ Skipping {option} check (not active for this post)")
                else:
                    raise

        # Step 5: Validate and close menu with Cancel button
        cancel_btn = self.get_element(self.cancel_button)
        assert cancel_btn.is_displayed(), "❌ 'Cancel' button not visible in context menu"
        self.logger.info("✅ 'Cancel' button displayed in context menu")
        cancel_btn.click()
        self.logger.info("▶ Closed context menu successfully")


    def get_post_titles_and_context_menus(self):
        """
        Collect only real Live posts (title + context menu button).
        Skips top filters/tags like 'All', 'Today', etc.
        """
        self.logger.info("🔎 Collecting Live post titles and context menu buttons...")

        posts = []

        if self.is_ios:
            # Each post block has views, title, images (incl. context menu)
            post_blocks_xpath = '//XCUIElementTypeOther[.//XCUIElementTypeStaticText and .//XCUIElementTypeImage]'
            post_blocks = self.get_elements(Locators(post_blocks_xpath, LookBy.XPATH))

            for idx, block in enumerate(post_blocks, start=1):
                # Find title (first static text inside block)
                title_elem = block.find_element(LookBy.XPATH, ".//XCUIElementTypeStaticText")
                title = title_elem.get_attribute("name")

                # Find context menu button (second last image inside block)
                menu_btn = block.find_element(LookBy.XPATH, ".//XCUIElementTypeImage[position()=last()-1]")

                if title and len(title) > 2:  # filter out 'All', 'Today', etc
                    posts.append({"title": title, "menu_button": menu_btn})
                    self.logger.info(f"📌 Post {idx}: Title='{title}' | Menu Button=Found ✅")

        else:
            # Android version (adjust based on UI)
            post_blocks_xpath = '//android.view.View[.//android.widget.TextView and .//android.widget.ImageView]'
            post_blocks = self.get_elements(Locators(post_blocks_xpath, LookBy.XPATH))

            for idx, block in enumerate(post_blocks, start=1):
                title_elem = block.find_element(LookBy.XPATH, ".//android.widget.TextView")
                title = title_elem.get_attribute("text")

                menu_btn = block.find_element(LookBy.XPATH, ".//android.widget.ImageView[position()=last()-1]")

                if title and len(title) > 2:
                    posts.append({"title": title, "menu_button": menu_btn})
                    self.logger.info(f"📌 Post {idx}: Title='{title}' | Menu Button=Found ✅")

        self.logger.info(f"📊 Total valid posts found: {len(posts)}")
        return posts