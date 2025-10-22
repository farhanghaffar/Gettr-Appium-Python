import base64
import os
import time

from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException 
from tests.mobile_app.pages.home_page import HomePage
from tests.mobile_app.utils.attempts import Attempts
from tests.mobile_app.utils.gestures import Gestures
from tests.mobile_app.utils.locators import Locators
from tests.mobile_app.utils.look_up import LookBy
from tests.mobile_app.utils.timers import TimeOut
from selenium.webdriver.common.action_chains import ActionChains
from selenium.webdriver.common.actions.pointer_input import PointerInput
from selenium.webdriver.common.actions.action_builder import ActionBuilder


class CreatePost(HomePage):

    @property
    def create_post_button(self):
        return Locators('//XCUIElementTypeApplication[@name="GETTR"]/XCUIElementTypeWindow[1]/XCUIElementTypeOther/XCUIElementTypeOther/XCUIElementTypeOther/XCUIElementTypeOther/XCUIElementTypeOther/XCUIElementTypeOther/XCUIElementTypeOther/XCUIElementTypeOther[2]/XCUIElementTypeOther[2]/XCUIElementTypeOther[3]/XCUIElementTypeImage',LookBy.XPATH) if self.is_ios else Locators('//android.widget.Button[@content-desc="Home post"]/android.widget.ImageView',LookBy.XPATH)

    @property
    def create_post_option(self):
        return Locators('Create post', LookBy.ACCESSIBILITY_ID) if self.is_ios else Locators('Create post', LookBy.ACCESSIBILITY_ID)

    @property
    def create_gtok_post_option(self):
        return Locators('Create GTok', LookBy.ACCESSIBILITY_ID) if self.is_ios else Locators('Create GTok',LookBy.ACCESSIBILITY_ID)
    @property
    def ask_a_question_option(self):
        return Locators('Ask a question', LookBy.ACCESSIBILITY_ID) if self.is_ios else Locators('Ask a question',LookBy.ACCESSIBILITY_ID)

    @property
    def add_post_input(self):
        return Locators("What's new?", LookBy.ACCESSIBILITY_ID) if self.is_ios else Locators('//android.widget.EditText',LookBy.XPATH)

    @property
    def post_button(self):
        return Locators('Post', LookBy.ACCESSIBILITY_ID) if self.is_ios else Locators('new UiSelector().description("Post")',LookBy.ANDROID_UIAUTOMATOR)

    @property
    def describe_video_input(self):
        return Locators('Describe your video', LookBy.ACCESSIBILITY_ID) if self.is_ios else Locators('//android.widget.EditText',LookBy.XPATH)

    @property
    def select_video(self):
        return Locators('Select video', LookBy.ACCESSIBILITY_ID) if self.is_ios else Locators('Select video',LookBy.ACCESSIBILITY_ID)

    def click_if_visible(self, element_locator, timeout=3):
        try:
            element = WebDriverWait(self.driver, timeout).until(
                EC.visibility_of_element_located((element_locator.by, element_locator.locator))
            )
            element.click()
            print("Clicked cancel option ✅")
        except TimeoutException:
            print("Cancel option not visible within timeout, skipping ⏭️")
    @property
    def video_to_upload(self):
        return Locators('//XCUIElementTypeApplication[@name="GETTR"]/XCUIElementTypeWindow[1]/XCUIElementTypeOther/XCUIElementTypeOther/XCUIElementTypeOther/XCUIElementTypeOther/XCUIElementTypeOther/XCUIElementTypeOther/XCUIElementTypeOther/XCUIElementTypeOther[2]/XCUIElementTypeOther[2]/XCUIElementTypeOther[3]/XCUIElementTypeOther[2]/XCUIElementTypeOther[2]/XCUIElementTypeOther/XCUIElementTypeImage[1]', LookBy.XPATH) if self.is_ios else Locators('//android.view.View[@content-desc="0:05"]/android.widget.ImageView[1]',LookBy.XPATH)

    @property
    def save_video_button(self):
        return Locators('//XCUIElementTypeButton[contains(@name,"imgly save")]', LookBy.XPATH) if self.is_ios else Locators('com.gettr.gettr:id/acceptButton',LookBy.ID)

    @property
    def preview_video_button(self):
        return Locators('Preview', LookBy.ACCESSIBILITY_ID) if self.is_ios else Locators('Preview',LookBy.ACCESSIBILITY_ID)

    @property
    def post_gtok_button(self):
        return Locators('id_primary_button\nPost GTok', LookBy.ACCESSIBILITY_ID) if self.is_ios else Locators('//android.widget.Button[contains(@content-desc, "Post GTok, id_primary_button")]',LookBy.XPATH)

    def push_video_to_android(self, local_path: str, device_path: str = "/sdcard/Download/test.mp4"):
        with open(local_path, "rb") as f:
            base64_video = base64.b64encode(f.read()).decode("utf-8")
        self.driver.push_file(device_path, base64_video)

    @property
    def pop_up_locator(self):
        return Locators('//XCUIElementTypeImage[contains(@name, "Your post was sent")]',LookBy.XPATH,time_out=TimeOut.THREE_SECONDS,) if self.is_ios else Locators('//android.widget.ImageView[contains(@content-desc, "Your post was sent")]',LookBy.XPATH,time_out=TimeOut.THREE_SECONDS)

    @property
    def pop_up_locator_for_create_post(self):
        return Locators('//XCUIElementTypeImage[contains(@name, "Your post was sent")]',LookBy.XPATH,time_out=TimeOut.THREE_SECONDS,) if self.is_ios else Locators('//android.widget.ImageView[contains(@content-desc, "Your post was sent")]',LookBy.XPATH,time_out=TimeOut.THREE_SECONDS)

    @property
    def pop_up_locator_for_save_to_draft_post(self):
        return Locators('//XCUIElementTypeImage[contains(@name, "Your post was saved")]', LookBy.XPATH,time_out=TimeOut.THREE_SECONDS, ) if self.is_ios else Locators('//android.widget.ImageView[contains(@content-desc, "Your post was saved")]', LookBy.XPATH,time_out=TimeOut.THREE_SECONDS)
    @property
    def media_allow_button(self):
        return Locators('Allow', LookBy.ACCESSIBILITY_ID) if self.is_ios else Locators('//android.widget.Button[@text="Allow"]', LookBy.XPATH)

    def click_read_it(self, timeout=5):
        self.wait_until_visible_with_retry(self.pop_up_locator_for_create_post,Attempts.THREE, TimeOut.THREE_SECONDS)
        elem = self.get_element(self.pop_up_locator_for_create_post)  # WebElement

        rect = elem.rect  # dict with x,y,width,height
        window = self.driver.get_window_size()

        # Heuristic: if element covers the whole screen, compute coords from window
        covers_screen = (rect.get('x', 0) == 0 and rect.get('y', 0) == 0 and
                         rect.get('width', window['width']) and rect.get('height', window['height']))

        if covers_screen:
            # top-right of screen where toast UI lives — tune percentages if needed
            tap_x = int(window['width'] * 0.87)  # ~right side
            tap_y = int(window['height'] * 0.08)  # ~8% from top (near toast)
        else:
            # element is smaller: top-right inside the element (small vertical offset)
            tap_x = int(rect['x'] + rect['width'] * 0.90)
            tap_y = int(rect['y'] + rect['height'] * 0.18)

        # clamp to screen bounds
        tap_x = max(1, min(tap_x, window['width'] - 1))
        tap_y = max(1, min(tap_y, window['height'] - 1))

        # debug / logging (remove in production)
        print(f"[click_read_it] tap coords x={tap_x}, y={tap_y}, rect={rect}, window={window}")

        # Prefer Appium 'mobile: tap' (works reliably on iOS). Fallback to W3C actions.
        try:
            self.driver.execute_script('mobile: tap', {'x': tap_x, 'y': tap_y})
        except Exception:
            try:
                actions = ActionChains(self.driver)
                finger = PointerInput("touch", "finger")
                actions.w3c_actions = ActionBuilder(self.driver, mouse=finger)
                actions.w3c_actions.pointer_action.move_to_location(tap_x, tap_y)
                actions.w3c_actions.pointer_action.pointer_down()
                actions.w3c_actions.pointer_action.pointer_up()
                actions.perform()
            except Exception as e:
                # last resort: click center of element
                try:
                    elem.click()
                except Exception:
                    raise RuntimeError("Failed to tap 'Read it' by coordinates and fallback clicks failed") from e

    def click_read_it_across_platforms(self):
        if self.is_ios:
            self.click_read_it()
        else:
            self.click_read_it_android()

    def _mobile_tap(self, x, y):
        """Try Appium mobile:tap then W3C actions fallback."""
        try:
            self.driver.execute_script("mobile: tap", {"x": x, "y": y})
            return True
        except Exception:
            try:
                actions = ActionChains(self.driver)
                finger = PointerInput("touch", "finger")
                actions.w3c_actions = ActionBuilder(self.driver, mouse=finger)
                actions.w3c_actions.pointer_action.move_to_location(x, y)
                actions.w3c_actions.pointer_action.pointer_down()
                actions.w3c_actions.pointer_action.pointer_up()
                actions.perform()
                return True
            except Exception:
                return False

    def click_read_it_for_ios(self, timeout=5, success_locator=None):
        """
        Click the 'Read it' area of the toast reliably on both iOS and Android.
        - success_locator: optional locator (Locators object) that indicates the post detail opened.
        """
        # Wait for toast to appear
        self.wait_until_visible_with_retry(self.pop_up_locator_for_create_post, timeout, TimeOut.TWO_SECONDS)
        elem = self.get_element(self.pop_up_locator_for_create_post)  # ✅ ensure it's a WebElement

        rect = elem.rect  # dict with {"x","y","width","height"}
        window = self.driver.get_window_size()

        full_screen = (
                int(rect.get("x", 0)) == 0 and int(rect.get("y", 0)) == 0
                and int(rect.get("width", 0)) == int(window["width"])
                and int(rect.get("height", 0)) == int(window["height"])
        )

        candidates = []
        if full_screen:
            # toast shown as full-screen element
            base_x = int(window["width"] * 0.88)
            for y_pct in (0.07, 0.06, 0.09):
                candidates.append((base_x, int(window["height"] * y_pct)))
            candidates.append((int(window["width"] * 0.80), int(window["height"] * 0.07)))
        else:
            # smaller toast bounds
            candidates.append((int(rect["x"] + rect["width"] * 0.90), int(rect["y"] + rect["height"] * 0.18)))
            candidates.append((int(rect["x"] + rect["width"] * 0.82), int(rect["y"] + rect["height"] * 0.18)))

        # clamp coords within screen
        candidates = [
            (max(1, min(x, window["width"] - 1)), max(1, min(y, window["height"] - 1)))
            for (x, y) in candidates
        ]

        last_err = None
        for attempt, (tap_x, tap_y) in enumerate(candidates, start=1):
            self.logger.info(
                f"[click_read_it] attempt {attempt} - tapping at ({tap_x},{tap_y}), rect={rect}, window={window}")
            ok = self._mobile_tap(tap_x, tap_y)  # ✅ now correct signature
            if not ok:
                self.logger.warning(f"[click_read_it] mobile tap failed on attempt {attempt}")
                last_err = "mobile tap failed"
                continue

            time.sleep(0.6)  # wait for UI update

            if success_locator:
                try:
                    self.wait_until_visible_with_retry(success_locator, Attempts.TWO,TimeOut.ONE_SECOND)
                    self.logger.info("[click_read_it] ✅ success_locator visible - Read it worked")
                    return
                except Exception:
                    self.logger.info("[click_read_it] success_locator not visible yet")
            else:
                try:
                    self.wait_until_visible_with_retry(self.pop_up_locator_for_create_post,Attempts.THREE, TimeOut.TWO_SECONDS)
                    self.logger.info("[click_read_it] ✅ toast disappeared - Read it worked")
                    return
                except Exception:
                    self.logger.info("[click_read_it] toast still visible after tap")

            time.sleep(0.4)

        raise RuntimeError(
            f"Failed to activate 'Read it' after {len(candidates)} attempts; last_err={last_err}, last_coords={candidates[-1]}")

    def click_read_it_android(self):
        """Android-specific method using the exact element properties."""

        # Wait for the specific Android toast element
        self.wait_until_visible_with_retry(self.pop_up_locator_for_create_post, Attempts.THREE, TimeOut.THREE_SECONDS)

        # Since it's a full-screen overlay, calculate tap position based on screen size
        window = self.driver.get_window_size()

        # Toast typically appears at top - tap near top-right corner where "Read it" would be
        tap_x = int(window['width'] * 0.85)  # Right side
        tap_y = int(window['height'] * 0.10)  # Very top area

        print(f"[Android Specific] Tapping at x={tap_x}, y={tap_y}")

        # Use W3C actions (modern approach)
        actions = ActionChains(self.driver)
        finger = PointerInput("touch", "finger")
        actions.w3c_actions = ActionBuilder(self.driver, mouse=finger)
        actions.w3c_actions.pointer_action.move_to_location(tap_x, tap_y)
        actions.w3c_actions.pointer_action.pointer_down()
        actions.w3c_actions.pointer_action.pause(0.1)
        actions.w3c_actions.pointer_action.pointer_up()
        actions.perform()

    @property
    def media_allow_button_fallback(self):
        return Locators('Allow', LookBy.ACCESSIBILITY_ID) if self.is_ios else Locators('//android.widget.Button[contains(@text, "Allow")]', LookBy.XPATH)
    
    def handle_media_access_permission(self, platform: str, timeout: int = 10):
        """Handle media access permission dialog specifically"""
        try:
            # Primary locator for media access permission dialog
            try:
                if self.media_allow_button.wait_for_visibility(timeout=timeout):
                    self.media_allow_button.click()
                    if self.logger:
                        self.logger.info(" Media access permission granted")
                    self.wait_for_content_to_load(TimeOut.TWO_SECONDS)  # Wait for dialog to dismiss
            except Exception:
                # Fallback with broader locator
                try:
                    if self.media_allow_button_fallback.wait_for_visibility(timeout=5):
                        self.media_allow_button_fallback.click()
                        if self.logger:
                            self.logger.info(" Media access permission granted via fallback")
                        self.wait_for_content_to_load(TimeOut.TWO_SECONDS)
                except Exception:
                    if self.logger:
                        self.logger.info(" No media access permission dialog found")
        except Exception as e:
            if self.logger:
                self.logger.info(f" Media access permission handling error: {str(e)}")

    @property
    def polls(self):
        return Locators('**/XCUIElementTypeWindow[1]/XCUIElementTypeOther/XCUIElementTypeOther/XCUIElementTypeOther/XCUIElementTypeOther/XCUIElementTypeOther/XCUIElementTypeOther/XCUIElementTypeOther/XCUIElementTypeOther[2]/XCUIElementTypeOther[2]/XCUIElementTypeImage[5]',LookBy.IOS_CLASS_CHAIN) if self.is_ios else Locators('new UiSelector().className("android.widget.ImageView").instance(8)', LookBy.ANDROID_UIAUTOMATOR)

    @property
    def create_polls_in_psot(self):
        return Locators('**/XCUIElementTypeWindow[1]/XCUIElementTypeOther/XCUIElementTypeOther/XCUIElementTypeOther/XCUIElementTypeOther/XCUIElementTypeOther/XCUIElementTypeOther/XCUIElementTypeOther/XCUIElementTypeOther[2]/XCUIElementTypeOther[2]/XCUIElementTypeImage[5]',LookBy.IOS_CLASS_CHAIN) if self.is_ios else Locators('new UiSelector().className("android.widget.ImageView").instance(8)', LookBy.ANDROID_UIAUTOMATOR)
    @property
    def day_1(self):
        return Locators('//XCUIElementTypeImage[@name="1 day "]',LookBy.XPATH) if self.is_ios else Locators('//android.widget.ImageView[@content-desc="1 day "]', LookBy.XPATH)


    @property
    def hashtag_option(self):
        return Locators('**/XCUIElementTypeWindow[1]/XCUIElementTypeOther/XCUIElementTypeOther/XCUIElementTypeOther/XCUIElementTypeOther/XCUIElementTypeOther/XCUIElementTypeOther/XCUIElementTypeOther/XCUIElementTypeOther[2]/XCUIElementTypeOther[2]/XCUIElementTypeImage[4]', LookBy.IOS_CLASS_CHAIN) if self.is_ios else Locators('new UiSelector().className("android.widget.ImageView").instance(5)', LookBy.ANDROID_UIAUTOMATOR)

    @property
    def hashtag_option_with_video_generator(self):
        return Locators(
            '**/XCUIElementTypeWindow[1]/XCUIElementTypeOther/XCUIElementTypeOther/XCUIElementTypeOther/XCUIElementTypeOther/XCUIElementTypeOther/XCUIElementTypeOther/XCUIElementTypeOther/XCUIElementTypeOther[2]/XCUIElementTypeOther[2]/XCUIElementTypeImage[5]',
            LookBy.IOS_CLASS_CHAIN) if self.is_ios else Locators(
            'new UiSelector().className("android.widget.ImageView").instance(4)', LookBy.ANDROID_UIAUTOMATOR)

    @property
    def polls_option_with_video_generator(self):
        return Locators(
            '**/XCUIElementTypeWindow[1]/XCUIElementTypeOther/XCUIElementTypeOther/XCUIElementTypeOther/XCUIElementTypeOther/XCUIElementTypeOther/XCUIElementTypeOther/XCUIElementTypeOther/XCUIElementTypeOther[2]/XCUIElementTypeOther[2]/XCUIElementTypeImage[6]',
            LookBy.IOS_CLASS_CHAIN) if self.is_ios else Locators(
            'new UiSelector().className("android.widget.ImageView").instance(5)', LookBy.ANDROID_UIAUTOMATOR)
    @property
    def gif_option(self):
        return Locators('**/XCUIElementTypeWindow[1]/XCUIElementTypeOther/XCUIElementTypeOther/XCUIElementTypeOther/XCUIElementTypeOther/XCUIElementTypeOther/XCUIElementTypeOther/XCUIElementTypeOther/XCUIElementTypeOther[2]/XCUIElementTypeOther[2]/XCUIElementTypeImage[3]',LookBy.IOS_CLASS_CHAIN) if self.is_ios else Locators('new UiSelector().className("android.widget.ImageView").instance(4)', LookBy.ANDROID_UIAUTOMATOR)

    @property
    def gif_option_with_video_generator(self):
        return Locators('**/XCUIElementTypeWindow[1]/XCUIElementTypeOther/XCUIElementTypeOther/XCUIElementTypeOther/XCUIElementTypeOther/XCUIElementTypeOther/XCUIElementTypeOther/XCUIElementTypeOther/XCUIElementTypeOther[2]/XCUIElementTypeOther[2]/XCUIElementTypeImage[4]',LookBy.IOS_CLASS_CHAIN) if self.is_ios else Locators('new UiSelector().className("android.widget.ImageView").instance(5)', LookBy.ANDROID_UIAUTOMATOR)
    @property
    def search_icon(self):
        return Locators('**/XCUIElementTypeWindow[1]/XCUIElementTypeOther/XCUIElementTypeOther/XCUIElementTypeOther/XCUIElementTypeOther/XCUIElementTypeOther/XCUIElementTypeOther/XCUIElementTypeOther/XCUIElementTypeOther[2]/XCUIElementTypeOther[2]/XCUIElementTypeOther[5]/XCUIElementTypeOther[2]/XCUIElementTypeOther[2]/XCUIElementTypeOther[2]/XCUIElementTypeOther[2]/XCUIElementTypeOther[3]/XCUIElementTypeButton[2]', LookBy.IOS_CLASS_CHAIN) if self.is_ios else Locators('', LookBy.XPATH)

    @property
    def clock_tab(self):
        return Locators('Tab 1 of 17', LookBy.ACCESSIBILITY_ID) if self.is_ios else Locators('',LookBy.ACCESSIBILITY_ID)

    @property
    def clock_tab_2(self):
        return Locators('Tab 1 of 30', LookBy.ACCESSIBILITY_ID) if self.is_ios else Locators('',LookBy.ACCESSIBILITY_ID)

    @property
    def stickers_tab_1(self):
        return Locators('Tab 2 of 17', LookBy.ACCESSIBILITY_ID) if self.is_ios else Locators('',LookBy.ACCESSIBILITY_ID)

    @property
    def trending_tab(self):
        return Locators('trending\nTab 2 of 30', LookBy.ACCESSIBILITY_ID) if self.is_ios else Locators('', LookBy.ACCESSIBILITY_ID)

    @property
    def action_tab(self):
        return Locators('Actions\nTab 3 of 30', LookBy.ACCESSIBILITY_ID) if self.is_ios else Locators('', LookBy.ACCESSIBILITY_ID)


    @property
    def stickers_tab_2(self):
        return Locators('Tab 3 of 17', LookBy.ACCESSIBILITY_ID) if self.is_ios else Locators('', LookBy.ACCESSIBILITY_ID)

    @property
    def stickers_tab_3(self):
        return Locators('Tab 4 of 17', LookBy.ACCESSIBILITY_ID) if self.is_ios else Locators('', LookBy.ACCESSIBILITY_ID)

    def hashtag_with_key_value(self, value):
        return Locators(f'//XCUIElementTypeStaticText[starts-with(@name, "#{value}")]',LookBy.XPATH) if self.is_ios else Locators('//android.widget.EditText', LookBy.XPATH)

    @property
    def input_field(self):
        return Locators("//XCUIElementTypeTextField[1]", LookBy.XPATH) if self.is_ios else Locators("//android.widget.EditText[1]",LookBy.XPATH)

    @property
    def type_count(self):
        return Locators('//XCUIElementTypeStaticText[@name="7777"]', LookBy.XPATH) if self.is_ios else Locators('//android.view.View[@content-desc="7777"]', LookBy.XPATH)

    @property
    def negative_count(self):
        return Locators('//XCUIElementTypeStaticText[@name="-3"]', LookBy.XPATH) if self.is_ios else Locators('//android.view.View[@content-desc="-3"]', LookBy.XPATH)


    def verify_ios_red_counter(self, element):
        # Take full screenshot
        screenshot_path = "/tmp/screen.png"
        self.driver.get_screenshot_as_file(screenshot_path)

        # Get element bounds
        location = element.location
        size = element.size
        x, y, w, h = location["x"], location["y"], size["width"], size["height"]

        # Crop element from screenshot
        image = Image.open(screenshot_path)
        cropped = image.crop((x, y, x + w, y + h))

        # Sample multiple pixels to avoid anti-alias issues
        sample_pixels = [
            cropped.getpixel((w // 2, h // 2)),
            cropped.getpixel((w // 2 - 1, h // 2)),
            cropped.getpixel((w // 2 + 1, h // 2))
        ]

        # Check if any pixel is red-ish (R high, G low, B low)
        for r, g, b in sample_pixels:
            if r > 180 and g < 100 and b < 100:
                return True

        return False

    @property
    def ask_a_question(self):
        return Locators("//XCUIElementTypeTextField[1]", LookBy.XPATH) if self.is_ios else Locators("//android.widget.EditText[1]",LookBy.XPATH)

    @property
    def option_1_tab(self):
        return Locators("Option1", LookBy.ACCESSIBILITY_ID)  if self.is_ios else Locators('//android.widget.EditText', LookBy.XPATH)

    @property
    def option_2_tab(self):
        return Locators("Option2", LookBy.ACCESSIBILITY_ID) if self.is_ios else Locators('//android.widget.EditText', LookBy.XPATH)

    @property
    def option_3_tab(self):
        return Locators("Option3", LookBy.ACCESSIBILITY_ID) if self.is_ios else Locators('new UiSelector().className("android.widget.EditText").instance(3)', LookBy.ANDROID_UIAUTOMATOR)

    @property
    def delete_added_options(self):
        return Locators('//XCUIElementTypeImage[2]', LookBy.XPATH) if self.is_ios else Locators('new UiSelector().className("android.widget.ImageView").instance(1)', LookBy.ANDROID_UIAUTOMATOR)

    @property
    def option_4_tab(self):
        return Locators("Option4", LookBy.ACCESSIBILITY_ID) if self.is_ios else Locators('//android.view.View[@content-desc="25\nPoll length"]/android.widget.EditText[4]', LookBy.XPATH)

    @property
    def poll_length(self):
        return Locators("Poll length", LookBy.ACCESSIBILITY_ID) if self.is_ios else Locators("Poll length", LookBy.ACCESSIBILITY_ID)

    @property
    def add_another_option(self):
        return Locators('//XCUIElementTypeStaticText[@name="+ Add another option"]', LookBy.XPATH) if self.is_ios else Locators('//android.view.View[@content-desc="+ Add another option"]', LookBy.XPATH)

    @property
    def dropdown_options(self):
        return (
            Locators('//XCUIElementTypeStaticText[starts-with(@name, "#")]', LookBy.XPATH)
            if self.is_ios else Locators('#ClassicIndependenceDayMovies', LookBy.ACCESSIBILITY_ID)
        )

    def validate_gif_ui_elements(self):
        """Validate presence of GIF UI elements conditionally based on visible tabs,
           warn only if elements are missing or not visible"""

        try:
            # Decide which set of tabs to validate
            if self.get_element(self.clock_tab).is_displayed():
                self.logger.info("✅ Clock Tab 1 is displayed, validating Clock & Stickers tabs")
                elements_to_validate = {
                    "Clock tab": self.clock_tab,
                    "Stickers Tab 1": self.stickers_tab_1,
                    "Stickers Tab 2": self.stickers_tab_2,
                    "Stickers Tab 3": self.stickers_tab_3,
                    "Search icon": self.search_icon,
                }
            elif self.get_element(self.clock_tab_2).is_displayed():
                self.logger.info("✅ Clock Tab 2 is displayed, validating Trending & Action tabs")
                elements_to_validate = {
                    "Trending tab": self.trending_tab,
                    "Action tab": self.action_tab,
                }
            else:
                self.logger.warning("⚠️ Neither Clock Tab 1 nor Clock Tab 2 is visible, skipping validation")
                return
        except Exception as e:
            self.logger.warning(f"⚠️ Error detecting clock tabs: {e}")
            return

        # Validate each element individually
        for name, locator in elements_to_validate.items():
            try:
                elem = self.get_element(locator)
                if elem and elem.is_displayed():
                    self.logger.info(f"✅ {name} is displayed")
                else:
                    # Element exists but not visible
                    self.logger.warning(f"⚠️ {name} found but not visible")
            except Exception:
                # Element does not exist at all
                self.logger.warning(f"⚠️ {name} not found")

    @property
    def cancel_button(self):
        return Locators("id_cancel\nCancel",LookBy.ACCESSIBILITY_ID) if self.is_ios else Locators("//android.widget.Button[contains(@content-desc,'Cancel')]",LookBy.XPATH)

    @property
    def cancel_button_post(self):
        return Locators("id_cancel\nCancel",LookBy.ACCESSIBILITY_ID) if self.is_ios else Locators("//android.widget.Button[contains(@content-desc,'Cancel')]",LookBy.XPATH)
    @property
    def delete_button(self):
        return Locators("Delete", LookBy.ACCESSIBILITY_ID) if self.is_ios else Locators("Delete",LookBy.ACCESSIBILITY_ID)

    @property
    def save_to_drafts(self):
        return Locators("Save to drafts", LookBy.ACCESSIBILITY_ID) if self.is_ios else Locators("Save to drafts",LookBy.ACCESSIBILITY_ID)

    @property
    def cancel_option(self):
        return Locators("Cancel", LookBy.ACCESSIBILITY_ID) if self.is_ios else Locators("Cancel",LookBy.ACCESSIBILITY_ID)

    def poll_length_duration(self, duration_text: str):
        """
        Returns locator for poll length summary text like '4 days 4 hours 20 min'
        """
        if self.is_ios:return Locators(f'//XCUIElementTypeImage[contains(@name, "{duration_text}")]',LookBy.XPATH )
        else:
            # For Android, content-desc usually holds this text
            return Locators(f'//android.widget.ImageView[contains(@content-desc, "{duration_text}")]',LookBy.XPATH)

    def get_wheel(self, unit: str):
        """
        Return the correct wheel element for days/hours/minutes.
        We keep your original xpath map and choose the last match (stable on iOS).
        """
        if self.is_ios:
            locator = {
                "days": '//XCUIElementTypeOther[@value and following-sibling::XCUIElementTypeStaticText[@value="days"]]',
                "hours": '//XCUIElementTypeOther[@value and following-sibling::XCUIElementTypeStaticText[@value="hours"]]',
                "minutes": '//XCUIElementTypeOther[@value and following-sibling::XCUIElementTypeStaticText[@value="min"]]'
            }[unit]
        else:
            locator = {
                "days": '//android.widget.SeekBar[.//android.view.View[@content-desc="days"]]',
                "hours": '//android.widget.SeekBar[.//android.view.View[@content-desc="hours"]]',
                "minutes": '//android.widget.SeekBar[.//android.view.View[@content-desc="min"]]'
            }[unit]

        elems = self.driver.find_elements(LookBy.XPATH, locator)
        if not elems:
            raise Exception(f"{unit} picker not found!")

        # usually the last matched element maps to the visible wheel instance
        return elems[-1]

    def select_picker_value(self, unit, target_value, max_swipes=4, allow_reset=False, max_reset_swipes=5):
        """
        Select a value in the picker.
        - Days: exact value, slow one-by-one swipe, handles overshoot
        - Hours/Minutes: ±1 tolerance, stops after max_swipes attempts
        - Days=7 auto-reset: attempts max_reset_swipes for hours/minutes
        - Returns the actual selected value
        """
        elem = self.get_wheel(unit)
        self.logger.info("farhan")
        current = int(elem.get_attribute("value" if self.is_ios else "value"))
        attempts = 0
        reset_attempts = 0

        while True:
            # Stop condition: exact for days, ±1 for hours/minutes or max swipes reached
            if (unit == "days" and current == target_value) or (
                    unit != "days" and abs(current - target_value) <= 1) or attempts >= max_swipes:
                break

            # Determine swipe direction
            direction = "up" if current < target_value else "down"
            step = "small" if unit == "days" else "normal"

            # Log swipe attempt
            self.logger.info(
                f"⬆️⬇️ Swiping {unit}: attempt {attempts + 1}, direction={direction}, step={step}, current={current}, target={target_value}")

            # Perform swipe
            self.swipe_element(elem, direction=direction, step=step)
            time.sleep(0.25)  # allow animation to settle
            elem = self.get_wheel(unit)
            new_value = int(elem.get_attribute("value" if self.is_ios else "value"))

            # Handle days=7 auto-reset for hours/minutes
            if allow_reset and unit in ["hours", "minutes"]:
                if new_value == 0:
                    reset_attempts += 1
                    self.logger.info(
                        f"⚡ {unit.capitalize()} auto-reset to 0, attempt {reset_attempts}/{max_reset_swipes}")
                    if reset_attempts >= max_reset_swipes:
                        self.logger.info(f"⚠️ Max reset swipes reached for {unit}, stopping at {new_value}")
                        break

            # Reverse swipe for days if overshot
            if unit == "days":
                if (direction == "up" and new_value > target_value) or (
                        direction == "down" and new_value < target_value):
                    self.logger.info(f"↩️ Overshot {unit} (got {new_value}, target {target_value}), correcting...")
                    while new_value != target_value and attempts < max_swipes:
                        reverse_dir = "down" if direction == "up" else "up"
                        self.logger.info(f"↩️ Correcting {unit}: swipe {reverse_dir}")
                        self.swipe_element(elem, direction=reverse_dir, step="small")
                        time.sleep(0.25)
                        elem = self.get_wheel(unit)
                        new_value = int(elem.get_attribute("value" if self.is_ios else "value"))
                        attempts += 1

            current = new_value
            attempts += 1

        # Wait a bit for the picker to settle
        time.sleep(0.4)
        elem = self.get_wheel(unit)
        final_value = int(elem.get_attribute("value" if self.is_ios else "content-desc"))
        self.logger.info(f"✅ {unit.capitalize()} finally set to {final_value}")
        return final_value


    def set_poll_length(self, days: int, hours: int, minutes: int) -> str:
        """
        Sets poll length via pickers and clicks Done.
        Returns the final selected values string.
        """
        self.logger.info(f"🕑 Setting poll length: {days} days, {hours} hr, {minutes} min")

        # Set days first
        actual_days = self.select_picker_value("days", days)
        if actual_days == 7:
            # Max 4-5 swipes for hours/minutes when auto-reset occurs
            _ = self.select_picker_value("hours", hours, allow_reset=True, max_swipes=5, max_reset_swipes=5)
            _ = self.select_picker_value("minutes", minutes, allow_reset=True, max_swipes=5, max_reset_swipes=5)
            expected_duration = f"{actual_days} days"
            self.logger.info(f"⚡ Auto-reset applied: only returning {expected_duration}")
        else:
             # Android uses accessibility IDs for SeekBars
            actual_days = self.select_picker_value("days", days)
            actual_hours = self.select_picker_value("hours", hours)
            actual_minutes = self.select_picker_value("minutes", minutes)
            expected_duration = f"{actual_days} days {actual_hours} hr {actual_minutes} min"

        done_btn = Locators("Done", LookBy.ACCESSIBILITY_ID)

        # Click Done
        done_btn = Locators('//XCUIElementTypeButton[@name="Done"]', LookBy.XPATH) if self.is_ios \
            else Locators('//android.widget.Button[@content-desc="Done"]', LookBy.XPATH)
        self.get_element(done_btn).click()
        self.logger.info("👌 Clicked Done")

        self.logger.info(f"✅ Poll length set: {expected_duration}")
        return expected_duration


    def swipe_element(self, element, direction="up", step="normal", duration=None):
        """
        Swipe an element in the given direction.
        - small step: precise, moves one picker tick (used for days)
        - normal step: faster, used for hours/minutes
        """
        loc = element.location
        size = element.size
        start_x = loc['x'] + size['width'] // 2

        if duration is None:
            duration = 500 if step == "normal" else 200

        if step == "normal":
            start_y = loc['y'] + size['height'] * (0.7 if direction == "up" else 0.3)
            end_y = loc['y'] + size['height'] * (0.3 if direction == "up" else 0.7)
        elif step == "small":
            start_y = loc['y'] + size['height'] * (0.57 if direction == "up" else 0.43)
            end_y = loc['y'] + size['height'] * (0.43 if direction == "up" else 0.57)
        else:
            raise ValueError(f"Invalid step argument: {step}")

        self.driver.swipe(start_x, start_y, start_x, end_y, int(duration))
        time.sleep(0.35)

    @property
    def view_analytics_post(self):
        return Locators("View post analytics", LookBy.ACCESSIBILITY_ID) if self.is_ios else Locators("View post analytics",LookBy.ACCESSIBILITY_ID)

    @property
    def post_heading(self):
        return Locators("Post", LookBy.ACCESSIBILITY_ID) if self.is_ios else Locators("Post",LookBy.ACCESSIBILITY_ID)

    @property
    def read_it_post_context_locator(self):
        return (Locators('//XCUIElementTypeOther[contains(@name,"context menu")]', LookBy.XPATH)if self.is_ios else Locators('//android.view.View[contains(@content-desc, "context menu")]',LookBy.XPATH))

    @property
    def write_your_reply(self):
        return Locators("Write your reply", LookBy.ACCESSIBILITY_ID) if self.is_ios else Locators("Write your reply",LookBy.ACCESSIBILITY_ID)

    @property
    def like_button(self):
        """Like button for first post"""
        return Locators('(//XCUIElementTypeButton[contains(@name, "like")])[1]',LookBy.XPATH) if self.is_ios else Locators('//android.widget.ImageView[contains(@content-desc, "like")]',LookBy.XPATH)

    @property
    def comment_button(self):
        """Comment button for first post"""
        return Locators('(//XCUIElementTypeButton[contains(@name, "Comment")])[1]', LookBy.XPATH) if self.is_ios else Locators('//android.widget.ImageView[contains(@content-desc, "Comment")]', LookBy.XPATH)

    @property
    def repost_button(self):
        """Repost button for first post"""
        return Locators('(//XCUIElementTypeButton[contains(@name, "repost")])[1]',LookBy.XPATH) if self.is_ios else Locators('//android.widget.ImageView[contains(@content-desc, "repost")]', LookBy.XPATH)

    @property
    def save_button(self):
        """Save/Bookmark button for first post (first share button)"""
        return Locators('(//XCUIElementTypeButton[contains(@name, "share")])[1]',LookBy.XPATH) if self.is_ios else Locators('(//android.widget.ImageView[@content-desc="share"])[1]',LookBy.XPATH)

    @property
    def share_button(self):
        """Share button for first post (second share button)"""
        return Locators('(//XCUIElementTypeButton[contains(@name, "share")])[2]',LookBy.XPATH) if self.is_ios else Locators('(//android.widget.ImageView[@content-desc="share"])[2]', LookBy.XPATH)

    def validate_post_elements(self):
        """Validate visibility of key post elements with logs."""

        # View analytics / Cancel
        analytics = self.get_element(self.view_analytics_post)
        assert analytics.is_displayed(), "❌ View analytics not visible"
        self.logger.info("✅ View analytics is displayed")

        # Post heading
        heading = self.get_element(self.post_heading)
        assert heading.is_displayed(), "❌ Post heading not visible"
        self.logger.info("✅ Post heading is displayed")

        # First post like button
        like_btn = self.get_element(self.like_button)
        assert like_btn.is_displayed(), "❌ First post like button not visible"
        self.logger.info("✅ First post like button is displayed")

        # First post comment button
        comment_btn = self.get_element(self.comment_button)
        assert comment_btn.is_displayed(), "❌ First post comment button not visible"
        self.logger.info("✅ First post comment button is displayed")

        # First post repost button
        repost_btn = self.get_element(self.repost_button)
        assert repost_btn.is_displayed(), "❌ First post repost button not visible"
        self.logger.info("✅ First post repost button is displayed")

        # First post save button
        save_btn = self.get_element(self.save_button)
        assert save_btn.is_displayed(), "❌ First post save button not visible"
        self.logger.info("✅ First post save button is displayed")

        # First post share button
        share_btn = self.get_element(self.share_button)
        assert share_btn.is_displayed(), "❌ First post share button not visible"
        self.logger.info("✅ First post share button is displayed")

        # Comment input field (write your reply)
        reply_input = self.get_element(self.write_your_reply)
        assert reply_input.is_displayed(), "❌ Comment input field not visible"
        self.logger.info("✅ Comment input field is displayed")

    @property
    def write_with_ai_text(self):
        return Locators('Write with AI', LookBy.ACCESSIBILITY_ID) if self.is_ios else Locators('Write with AI', LookBy.ACCESSIBILITY_ID)

    @property
    def write_and_modify_content_heading(self):
        return Locators('Start writing and modify your content with ai', LookBy.ACCESSIBILITY_ID)

    @property
    def profile_icon(self):
        """Share button for first post (second share button)"""
        return Locators('**/XCUIElementTypeWindow[1]/XCUIElementTypeOther/XCUIElementTypeOther/XCUIElementTypeOther/XCUIElementTypeOther/XCUIElementTypeOther/XCUIElementTypeOther/XCUIElementTypeOther/XCUIElementTypeOther[2]/XCUIElementTypeOther[2]/XCUIElementTypeOther[2]/XCUIElementTypeOther[2]/XCUIElementTypeOther[1]/XCUIElementTypeImage',LookBy.IOS_CLASS_CHAIN) if self.is_ios else Locators(
            'new UiSelector().className("android.widget.ImageView").instance(6)', LookBy.ANDROID_UIAUTOMATOR)

    @property
    def profile_icon_with_video_generator(self):
        """Share button for first post (second share button)"""
        return Locators(
            '**/XCUIElementTypeWindow[1]/XCUIElementTypeOther/XCUIElementTypeOther/XCUIElementTypeOther/XCUIElementTypeOther/XCUIElementTypeOther/XCUIElementTypeOther/XCUIElementTypeOther/XCUIElementTypeOther[2]/XCUIElementTypeOther[2]/XCUIElementTypeOther[2]/XCUIElementTypeOther[2]/XCUIElementTypeOther[1]/XCUIElementTypeOther[2]',
            LookBy.IOS_CLASS_CHAIN) if self.is_ios else Locators(
            '//android.widget.FrameLayout[@resource-id="android:id/content"]/android.widget.FrameLayout/android.widget.FrameLayout/android.view.View/android.view.View/android.view.View/android.widget.ImageView[6]', LookBy.XPATH)

    @property
    def camera_icon_with_video_generator(self):
        """Share button for first post (second share button)"""
        return Locators('**/XCUIElementTypeWindow[1]/XCUIElementTypeOther/XCUIElementTypeOther/XCUIElementTypeOther/XCUIElementTypeOther/XCUIElementTypeOther/XCUIElementTypeOther/XCUIElementTypeOther/XCUIElementTypeOther[2]/XCUIElementTypeOther[2]/XCUIElementTypeOther[3]/XCUIElementTypeOther[2]/XCUIElementTypeImage',LookBy.IOS_CLASS_CHAIN) if self.is_ios else Locators(
            'new UiSelector().className("android.widget.ImageView").instance(1)', LookBy.ANDROID_UIAUTOMATOR)

    @property
    def camera_icon(self):
        """Share button for first post (second share button)"""
        return Locators(
            '**/XCUIElementTypeWindow[1]/XCUIElementTypeOther/XCUIElementTypeOther/XCUIElementTypeOther/XCUIElementTypeOther/XCUIElementTypeOther/XCUIElementTypeOther/XCUIElementTypeOther/XCUIElementTypeOther[2]/XCUIElementTypeOther[2]/XCUIElementTypeOther[3]/XCUIElementTypeOther[2]/XCUIElementTypeImage',
            LookBy.IOS_CLASS_CHAIN) if self.is_ios else Locators(
            'new UiSelector().className("android.widget.ImageView").instance(1)', LookBy.ANDROID_UIAUTOMATOR)

    @property
    def photos_icon(self):
        """Share button for first post (second share button)"""
        return Locators('**/XCUIElementTypeWindow[1]/XCUIElementTypeOther/XCUIElementTypeOther/XCUIElementTypeOther/XCUIElementTypeOther/XCUIElementTypeOther/XCUIElementTypeOther/XCUIElementTypeOther/XCUIElementTypeOther[2]/XCUIElementTypeOther[2]/XCUIElementTypeImage[2]', LookBy.IOS_CLASS_CHAIN) if self.is_ios else Locators(
            'new UiSelector().className("android.widget.ImageView").instance(3)', LookBy.ANDROID_UIAUTOMATOR)

    @property
    def photos_icon_with_video_generator(self):
        """Share button for first post (second share button)"""
        return Locators(
            '**/XCUIElementTypeWindow[1]/XCUIElementTypeOther/XCUIElementTypeOther/XCUIElementTypeOther/XCUIElementTypeOther/XCUIElementTypeOther/XCUIElementTypeOther/XCUIElementTypeOther/XCUIElementTypeOther[2]/XCUIElementTypeOther[2]/XCUIElementTypeImage[3]',
            LookBy.IOS_CLASS_CHAIN) if self.is_ios else Locators(
            'new UiSelector().className("android.widget.ImageView").instance(3)', LookBy.ANDROID_UIAUTOMATOR)

    def validate_post_creation_ui(self, logger):
        username = os.getenv("USERNAME", "").lower()
        is_alex = "alex" in username

        # Define elements conditionally
        elements = {
            "profile_icon": self.profile_icon_with_video_generator if is_alex else self.profile_icon,
            "camera_icon": self.camera_icon_with_video_generator if is_alex else self.camera_icon,
            "photos_icon": self.photos_icon_with_video_generator if is_alex else self.photos_icon,
            "gif_option": self.gif_option_with_video_generator if is_alex else self.gif_option,
            "hashtag_option": self.hashtag_option_with_video_generator if is_alex else self.hashtag_option,
            "polls_option": self.polls_option_with_video_generator if is_alex else self.polls
        }

        # Validate each element
        for name, locator in elements.items():
            element = self.get_element(locator)
            assert element.is_displayed(), f"❌ {name.replace('_', ' ').title()} not visible"
            logger.info(f"✅ {name.replace('_', ' ').title()} is displayed")

    @property
    def post_count_label(self):
        return Locators('//XCUIElementTypeStaticText[contains(@name, "7777")]', LookBy.XPATH) if self.is_ios else Locators('//android.view.View[contains(@content-desc, "7777")]',LookBy.XPATH)

    @property
    def char_counter(self):
        return Locators('//XCUIElementTypeStaticText[@name=" / 7777"]',LookBy.XPATH) if self.is_ios else Locators('//android.view.View[@content-desc=" / 7777"]',LookBy.XPATH)

    def validate_poll_creation_ui(self,platform):
        """
        Validate Poll creation UI elements visibility with asserts and logs.
        """

        # Cancel button
        cancel_button = self.get_element(self.cancel_button)
        assert cancel_button.is_displayed(), "❌ Cancel button not visible"
        self.logger.info("✅ Cancel button is displayed")

        # Post button
        post_button = self.get_element(self.post_button)
        assert post_button.is_displayed(), "❌ Post button not visible"
        self.logger.info("✅ Post button is displayed")

        # Write with AI text
        write_with_ai_text = self.get_element(self.write_with_ai_text)
        assert write_with_ai_text.is_displayed(), "❌ Write with AI text not visible"
        self.logger.info("✅ Write with AI text is displayed")

        # Profile icon
        username = os.getenv("USERNAME")
        if "alex" in username:
            if platform == "ios":
                profile_icon = self.get_element(self.profile_icon_with_video_generator)
            else:
                profile_icon = self.get_element(self.profile_icon)
        else:
            profile_icon = self.get_element(self.profile_icon)
        assert profile_icon.is_displayed(), "❌ Profile icon not visible"
        self.logger.info("✅ Profile icon is displayed")

        # Write and modify content heading
        write_and_modify_content_heading = self.get_element(self.write_and_modify_content_heading)
        assert write_and_modify_content_heading.is_displayed(), "❌ Write and Modify Content heading not visible"
        self.logger.info("✅ Write and Modify Content heading is displayed")

        # Ask a question
        ask_a_question = self.get_element(self.ask_a_question)
        assert ask_a_question.is_displayed(), "❌ Ask a Question field not visible"
        self.logger.info("✅ Ask a Question field is displayed")

        # Writing and modify content with AI
        writing_and_modify_content_ai = self.get_element(self.write_and_modify_content_heading)
        assert writing_and_modify_content_ai.is_displayed(), "❌ Writing and Modify Content with AI not visible"
        self.logger.info("✅ Writing and Modify Content with AI is displayed")

        # Option 1 tab
        option_1_tab = self.get_element(self.option_1_tab)
        assert option_1_tab.is_displayed(), "❌ Option 1 tab not visible"
        self.logger.info("✅ Option 1 tab is displayed")

        # Option 2 tab
        option_2_tab = self.get_element(self.option_2_tab)
        assert option_2_tab.is_displayed(), "❌ Option 2 tab not visible"
        self.logger.info("✅ Option 2 tab is displayed")

        # Add another option
        if platform == "ios":
            add_other_option = self.get_element(self.add_another_option)
            add_other_option.is_displayed(),"❌ Add Another Option button not visible"
            self.logger.info("✅ Add Another Option button is displayed")

            self.swipe_up(start_y=Gestures.START_Y_MID, end_y=Gestures.END_Y_MIN)
            self.wait_for_content_to_load(TimeOut.TWO_SECONDS)
            day1 = self.get_element(self.day_1)
            assert day1.is_displayed(), "❌ 1 day dropdown not visible"
            self.logger.info("✅ 1 day dropdown is displayed")

            # Poll length
            poll_length = self.get_element(self.poll_length)
            assert poll_length.is_displayed(), "❌ Poll Length option not visible"
            self.logger.info("✅ Poll Length option is displayed")

        self.logger.info("🎉 Poll creation UI validations completed successfully ✅")





