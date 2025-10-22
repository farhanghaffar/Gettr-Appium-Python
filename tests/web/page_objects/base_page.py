from abc import ABC
from selenium.webdriver.remote.webdriver import WebDriver
from selenium.webdriver.common.by import By
from selenium.common.exceptions import TimeoutException, NoSuchElementException
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time
import logging

from tests.app.utils.runtime_config import WEB_LOGIN_URL
from tests.web.utils.locators import Locators


class BasePage(ABC):
    def __init__(self, driver: WebDriver, logger: logging.Logger = None):
        self.driver = driver
        self.logger = logger or logging.getLogger(self.__class__.__name__)

    def open_login_page(self, base_url: str = None):
        """Navigate to the login page URL. Uses WEB_LOGIN_URL if not provided."""
        url = base_url or WEB_LOGIN_URL
        self.driver.get(url)
        self.wait_for_page_to_load()

    def log(self, message: str, level: int = logging.INFO):
        self.logger.log(level, message)

    def wait_for_timeout(self, milliseconds: int = 500):
        time.sleep(milliseconds / 1000.0)

    def wait_for_page_to_load(self, timeout: int = 30):
        try:
            WebDriverWait(self.driver, timeout).until(
                lambda d: d.execute_script("return document.readyState") == "complete"
            )
        except Exception as e:
            if self.logger:
                self.logger.warning(f"Page did not load in {timeout} seconds: {e}")

    def wait_until_visible_with_retry(
        self,
        by,
        value,
        max_attempts: int = 10,
        rest_time: int = 2,
        timeout_per_attempt: int = 5,
    ):
        attempt = 1
        last_exception = None
        while attempt <= max_attempts:
            try:
                if self.logger:
                    self.logger.info(f"[Attempt {attempt}] Waiting for: {value}")
                element = WebDriverWait(self.driver, timeout_per_attempt).until(
                    EC.visibility_of_element_located((by, value))
                )
                if self.logger:
                    self.logger.info(f"✅ Element visible: {value}")
                time.sleep(rest_time)
                return element
            except (TimeoutException, NoSuchElementException) as e:
                if self.logger:
                    self.logger.warning(f"❌ Attempt {attempt} failed: {e}")
                last_exception = e
                time.sleep(rest_time)
                attempt += 1
        raise TimeoutException(
            f"Element not visible after {max_attempts} attempts: {value}"
        ) from last_exception

    def get_element(self, locator: Locators):
        self.logger.info(f"Getting element:{locator.locator} using {locator.by}")
        return WebDriverWait(self.driver, locator.time_out).until(
            EC.presence_of_element_located((locator.by, locator.locator))
        )

    def get_elements(self, locator: Locators):
        self.logger.info(f"Getting element:{locator.locator} using {locator.by}")
        return WebDriverWait(self.driver, locator.time_out).until(
            EC.presence_of_all_elements_located((locator.by, locator.locator))
        )

    def click(self, locator: Locators):
        element = self.get_element(locator)
        element.click()

    def get_text(self, by, value) -> str:
        element = self.get_element(by, value)
        return element.text

    def enter_value_input_field(self, element, value: str):
        """Clear and enter value into a given input element."""
        element.clear()
        element.send_keys(value)

    def wait_for_url_contains(self, substring, timeout=10):
        """Wait until the current URL contains the given substring."""
        WebDriverWait(self.driver, timeout).until(lambda d: substring in d.current_url)
        return self.driver.current_url

    def get_element_in_parent(self, parent_elem, locator: Locators):
        """
        Find a child element from a parent element using a Locators object, with timeout support.
        Args:
            parent_elem: The WebElement to search within.
            locator: Locators object with locator, by, and time_out.
        Returns:
            The found WebElement.
        """
        self.logger.info(
            f"Getting child element: {locator.locator} using {locator.by} in parent element"
        )
        return WebDriverWait(parent_elem, locator.time_out).until(
            lambda elem: elem.find_element(locator.by, locator.locator)
        )

    def wait_until_visible_with_retry_in_element(
        self,
        parent_elem,
        by,
        value,
        max_attempts: int = 10,
        rest_time: int = 2,
        timeout_per_attempt: int = 5,
    ):
        """
        Wait until a child element is visible within a specific parent element, with retry logic.
        Args:
            parent_elem: The WebElement to search within.
            by: The locator strategy (e.g., By.XPATH).
            value: The locator string.
            max_attempts: Number of retry attempts.
            rest_time: Seconds to wait between attempts.
            timeout_per_attempt: Timeout for each attempt.
        Returns:
            The found WebElement.
        Raises:
            TimeoutException if not found after all attempts.
        """
        attempt = 1
        last_exception = None
        while attempt <= max_attempts:
            try:
                if self.logger:
                    self.logger.info(
                        f"[Attempt {attempt}] Waiting for child: {value} in parent element"
                    )
                element = WebDriverWait(parent_elem, timeout_per_attempt).until(
                    lambda elem: elem.find_element(by, value)
                )
                # Optionally check visibility (Selenium doesn't have EC for child context)
                if element.is_displayed():
                    if self.logger:
                        self.logger.info(f"✅ Child element visible: {value}")
                    time.sleep(rest_time)
                    return element
            except (TimeoutException, NoSuchElementException) as e:
                if self.logger:
                    self.logger.warning(f"❌ Attempt {attempt} failed for child: {e}")
                last_exception = e
                time.sleep(rest_time)
                attempt += 1
        raise TimeoutException(
            f"Child element not visible after {max_attempts} attempts: {value}"
        ) from last_exception
