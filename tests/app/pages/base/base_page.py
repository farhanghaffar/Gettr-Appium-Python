import time
from abc import ABC
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from tests.app.utils.locators import Locators
from tests.app.utils.look_up import LookBy
from tests.app.utils.timers import TimeOut
from selenium.common.exceptions import TimeoutException, NoSuchElementException


class BasePage(ABC):
    def __init__(self, *, driver, logger, **kwargs):
        self.driver = driver
        self.logger = logger

    def get_element(self, locator: Locators):
        self.logger.info(f"Getting element:{locator.locator} using {locator.by}")
        return WebDriverWait(self.driver, locator.time_out).until(
            EC.presence_of_element_located((locator.by, locator.locator))
        )

    def get_elements(self, locator: Locators):
        self.logger.info(f"Getting elements:{locator.locator} using {locator.by}")
        return WebDriverWait(self.driver, locator.time_out).until(
            EC.presence_of_all_elements_located((locator.by, locator.locator))
        )

    def click_element(self, locator: Locators):
        self.logger.info(f"Clicking Element:{locator.locator} using {locator.by}")
        self.get_element(locator).click()

    def set_element_text(self, locator, text):
        self.logger.info(f"Setting text for element:{locator.locator} {text=}")
        self.get_element(locator).send_keys(text)

    def clear_and_set_text(self, locator, text):
        """
        Clears the input field completely before setting new text.
        Works reliably on Android and iOS.
        """
        self.logger.info(f"Clearing Text for element:{locator.locator} {text=}")
        element = self.get_element(locator)
        element.click()
        time.sleep(0.2)
        element.clear()
        element.send_keys(text)

    def get_element_text(self, locator: Locators):
        return self.get_element(locator).text

    def get_element_text_by_attribute(self, locator: Locators, attribute_name):
        return self.get_element(locator).get_attribute(attribute_name)

    def wait_and_click_element(self, locator: Locators):
        self.wait_for_content_to_load()
        self.get_element(locator).click()

    def wait_for_content_to_load(self, timeout=TimeOut.TWO_SECONDS):
        time.sleep(timeout)

    def accept_allow_full_access_alert(self):
        self.driver.execute_script(
            "mobile: alert", {"action": "accept", "buttonLabel": "Allow Full Access"}
        )

    @property
    def go_back(self):
        return (
            Locators("//XCUIElementTypeImage[1]", LookBy.XPATH)
            if self.is_ios
            else Locators("//android.widget.ImageView[1]", LookBy.XPATH)
        )

    @property
    def cancel_button(self):
        return (
            Locators("Cancel", LookBy.ACCESSIBILITY_ID)
            if self.is_ios
            else Locators("Cancel", LookBy.ACCESSIBILITY_ID)
        )

    def is_element_visible(self, locator: Locators, timeout=10, message=None):
        """
        Wait until the element is visible on the screen.
        Raises AssertionError if the element is not visible within the timeout.

        Args:
            locator: Locator object with 'by' and 'locator' attributes.
            timeout (int): Maximum wait time in seconds. Defaults to 10.
            message (str): Optional custom failure message.
        """
        wait = WebDriverWait(self.driver, timeout)
        locator_tuple = (locator.by, locator.locator)

        try:
            self.logger.info(f"Waiting for element to be visible: {locator.locator}")
            # Wait until the element is both present and visible
            element = wait.until(EC.visibility_of_element_located(locator_tuple))
            self.logger.info(f"Element is visible: {locator.locator}")
            return element
        except Exception as e:
            failure_message = (
                message
                or f"message or Element not visible within {timeout}s: {locator.locator}"
            )
            self.logger.error(failure_message)
            raise AssertionError(failure_message) from e

    def is_element_displayed(self, locator, timeout=10):
        """
        Check if element is displayed. Fail test immediately if not.
        """
        wait = WebDriverWait(self.driver, timeout)
        try:
            self.logger.info(f"Waiting for visibility of element: {locator.locator}")
            by_value = locator.by if isinstance(locator.by, str) else locator.by.value
            locator_tuple = (by_value, locator.locator)

            element = wait.until(EC.presence_of_element_located(locator_tuple))
            if element.is_displayed():
                self.logger.info(f"Element displayed: {locator}")
                return True
            else:
                raise AssertionError(f"Element found but not visible: {locator}")
        except Exception as e:
            raise AssertionError(
                f"Element not displayed within {timeout}s: {locator}"
            ) from e

    @property
    def home_button(self):
        return (
            Locators("home", LookBy.ACCESSIBILITY_ID)
            if self.is_ios
            else Locators("home", LookBy.ACCESSIBILITY_ID)
        )

    def wait_until_visible_with_retry(self, locator, max_attempts=50, rest_time=3):
        """
        Waits until the element becomes visible on screen with retry mechanism.

        :param max_attempts: Maximum number of retries
        :param visible_timeout: How long to wait for visibility during each attempt
        :return: WebElement if found and visible, else raises last exception
        """
        attempt = 1
        while attempt <= max_attempts:
            try:
                self.logger.info(
                    f"[Attempt {attempt}] Waiting for visibility of element: {locator.locator}"
                )
                element = WebDriverWait(self.driver, rest_time).until(
                    EC.visibility_of_element_located((locator.by, locator.locator))
                )
                self.logger.info(f"Element visible: {locator}")
                return element
            except (NoSuchElementException, TimeoutException) as e:
                self.logger.info(f"Attempt {attempt} failed: {e}")
                time.sleep(rest_time)
                attempt += 1
        raise TimeoutException(
            f"Element not visible after {max_attempts} attempts: {locator}"
        )

    def wait_until_invisible_with_retry(
        self, locator, max_attempts=10, rest_time=1, min_total_wait=6
    ):
        """
        Waits until the element becomes invisible, retrying until it does or max attempts are reached.
        Ensures at least `min_total_wait` seconds are spent checking.

        :param locator: Locator object with 'by', 'locator', and 'time_out'
        :param max_attempts: Maximum number of retries
        :param rest_time: Delay between retries (in seconds)
        :param min_total_wait: Minimum total time to spend trying (in seconds)
        :return: True if element becomes invisible, else raises TimeoutException
        """
        attempt = 1
        start_time = time.time()

        while attempt <= max_attempts:
            try:
                self.logger.info(
                    f"[Attempt {attempt}] Waiting for invisibility of element: {locator.locator}"
                )
                is_invisible = WebDriverWait(self.driver, locator.time_out).until(
                    EC.invisibility_of_element_located((locator.by, locator.locator))
                )
                current_time = time.time()
                total_elapsed = current_time - start_time

                if is_invisible:
                    if total_elapsed < min_total_wait:
                        remaining_wait = min_total_wait - total_elapsed
                        self.logger.info(
                            f"Element became invisible early, waiting additional {remaining_wait:.2f}s to meet min wait"
                        )
                        time.sleep(remaining_wait)
                    self.logger.info(f"Element confirmed invisible: {locator}")
                    return True

            except TimeoutException as e:
                self.logger.info(f"❌ Attempt {attempt} failed (still visible): {e}")
            except NoSuchElementException:
                self.logger.info(f"Element not present in DOM anymore: {locator}")
                return True

            time.sleep(rest_time)
            attempt += 1

        raise TimeoutException(
            f"Element still visible after {max_attempts} attempts: {locator}"
        )

    def get_element_text_cross_platform(self, locator, platform: str):
        if platform == "android":
            return self.get_element_text_by_attribute(locator, "content-desc")
        else:  # iOS
            return self.get_element_text(locator)

    def swipe_up(self, start_y=0.7, end_y=0.3, duration=600):
        """
        Simple and reliable swipe up using driver.swipe()
        """
        window_size = self.driver.get_window_size()

        # Calculate coordinates for a substantial swipe
        start_x = window_size["width"] * 0.5
        _start_y = window_size["height"] * start_y
        _end_y = window_size["height"] * end_y
        self.driver.swipe(start_x, _start_y, start_x, _end_y, duration)
        time.sleep(0.3)

    def swipe_down(self, start_y=0.3, end_y=0.7, duration=600):
        """
        Simple and reliable swipe down using driver.swipe()
        """
        window_size = self.driver.get_window_size()

        # Calculate coordinates for a substantial swipe (reverse of swipe_up)
        start_x = window_size["width"] * 0.5
        _start_y = window_size["height"] * start_y
        _end_y = window_size["height"] * end_y

        self.driver.swipe(start_x, _start_y, start_x, _end_y, duration)

        time.sleep(0.3)

    def handle_allow_full_access_alert_if_present(
        self, platform: str, timeout: int = 2
    ):
        try:
            self.wait_for_content_to_load(timeout)

            if platform == "ios":
                try:
                    WebDriverWait(self.driver, timeout).until(EC.alert_is_present())
                    self.accept_allow_full_access_alert()
                    if self.logger:
                        self.logger.info(
                            "iOS full access alert accepted after content load"
                        )
                except Exception:
                    if self.logger:
                        self.logger.info("No iOS full access alert found — continuing")
        except Exception as e:
            if self.logger:
                self.logger.warning(f"Skipped wait/alert handling due to error: {e}")

    @property
    def home_create_post_button(self):
        return (
            Locators("Home post", LookBy.ACCESSIBILITY_ID)
            if self.is_ios
            else Locators("Home post", LookBy.ACCESSIBILITY_ID)
        )
    