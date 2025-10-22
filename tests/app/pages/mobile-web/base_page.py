import time
from abc import ABC
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.by import By
from selenium.webdriver.common.action_chains import ActionChains
from selenium.webdriver.common.keys import Keys
from tests.app.utils.locators import Locators
from tests.app.utils.look_up import LookBy
from tests.app.utils.timers import TimeOut
from selenium.common.exceptions import TimeoutException, NoSuchElementException


class BasePage(ABC):
    def __init__(self, *, driver, logger, **kwargs):
        self.driver = driver
        self.logger = logger

    def open_link(self, url: str = None):
        """Navigate to the login page URL. Uses WEB_LOGIN_URL if not provided."""
        self.driver.get(url)
        self.wait_for_page_to_load()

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
        """
        self.logger.info(f"Clearing Text for element:{locator.locator} {text=}")
        element = self.get_element(locator)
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

    def wait_for_page_to_load(self, timeout: int = 30):
        try:
            WebDriverWait(self.driver, timeout).until(
                lambda d: d.execute_script("return document.readyState") == "complete"
            )
        except Exception as e:
            self.logger.warning(f"Page did not load in {timeout} seconds: {e}")

    def is_element_visible(self, locator, timeout=TimeOut.TEN_SECONDS, message=None):
        """
        Waits for an element to become visible.

        Args:
            locator: Locator object with 'by' and 'locator' attributes.
            timeout (int): Maximum wait time in seconds. Defaults to 10.
            message (str): Optional custom message for assertion failure.

        Returns:
            bool: True if element is visible within timeout.

        Raises:
            AssertionError: If element is not visible within timeout.
        """
        try:
            wait = WebDriverWait(self.driver, timeout)
            element = wait.until(
                EC.visibility_of_element_located((locator.by, locator.locator))
            )
            return element
        except Exception as e:
            failure_message = (
                message or f"Element not displayed within {timeout}s: {locator.locator}"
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
            locator_tuple = (locator.by, locator.locator)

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
        # For web, just return the text
        return self.get_element_text(locator)

    def scroll_down(self, pixels=500):
        """
        Scroll down the page by specified pixels.
        """
        self.driver.execute_script(f"window.scrollBy(0, {pixels});")

    def scroll_up(self, pixels=500):
        """
        Scroll up the page by specified pixels.
        """
        self.driver.execute_script(f"window.scrollBy(0, -{pixels});")

    def scroll_to_element(self, locator: Locators):
        """
        Scroll to make the element visible.
        """
        element = self.get_element(locator)
        self.driver.execute_script("arguments[0].scrollIntoView();", element)
