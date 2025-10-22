"""
Examples demonstrating how to use the test helper decorators.

This file shows various usage patterns for the @page_source_logger
decorator and related utilities. Use these examples as a reference when applying
the decorator to new test files.
"""

import pytest
from tests.app.utils.test_helpers import page_source_logger


# ============================================================================
# EXAMPLE 1: Basic usage with app_driver fixture (most common pattern)
# ============================================================================


@pytest.mark.smoke
@page_source_logger()
def test_basic_example_with_app_driver(app_driver, logger, platform, env):
    """
    Example test showing basic usage of the decorator with app_driver fixture.

    The decorator will automatically log page source if this test fails.
    """
    driver = app_driver["driver"]
    platform = app_driver["platform"]

    # Your test code here
    logger.info(f"Running test on {platform}")

    # Example: Navigate to a page and perform some action
    driver.get("https://example.com")

    # If this assertion fails, the decorator will log the page source
    assert "Expected Content" in driver.page_source


# ============================================================================
# EXAMPLE 2: Usage with different fixture patterns
# ============================================================================


@page_source_logger()
def test_with_session_driver(session_driver, logger):
    """
    Example showing how to use the decorator with session-scoped drivers.

    Note: The decorator works with any fixture that provides a driver,
    whether function-scoped (app_driver) or session-scoped (session_driver).
    """
    driver = session_driver  # Direct driver reference

    # Your test code here
    logger.info("Running test with session driver")

    # If this fails, page source will be logged
    assert driver.title == "Expected Title"


# ============================================================================
# EXAMPLE 3: Multiple tests in one file using the decorator
# ============================================================================


class TestLoginScenarios:
    """Example test class showing multiple decorated test methods."""

    @pytest.mark.parametrize("username", ["user1", "user2", "user3"])
    @page_source_logger()
    def test_multiple_login_scenarios(self, app_driver, logger, username):
        """
        Example of using the decorator with parametrized tests.

        Each parameter combination will have page source logged if it fails.
        """
        driver = app_driver["driver"]

        logger.info(f"Testing login with username: {username}")

        # Navigate to login page
        driver.get("https://example.com/login")

        # Enter credentials
        username_field = driver.find_element("id", "username")
        username_field.send_keys(username)

        password_field = driver.find_element("id", "password")
        password_field.send_keys("password123")

        # Submit form
        driver.find_element("id", "login-button").click()

        # If any assertion fails, page source will be logged
        assert "/dashboard" in driver.current_url


# ============================================================================
# EXAMPLE 4: Custom driver key (advanced usage)
# ============================================================================

from tests.app.utils.test_helpers import log_page_source_on_failure


@log_page_source_on_failure(driver_key="webdriver")
def test_with_custom_driver_key(webdriver, logger):
    """
    Example showing advanced usage with custom driver key.

    Use this when your fixture uses a different key name for the driver.
    """
    # In this example, the fixture provides 'webdriver' directly
    # instead of a dictionary with 'driver' key

    logger.info("Running test with custom driver key")

    # If this fails, page source will be logged
    assert webdriver.name == "chrome"


# ============================================================================
# EXAMPLE 5: Without decorator (for comparison)
# ============================================================================


def test_without_decorator(app_driver, logger):
    """
    Example showing what a test looks like WITHOUT the decorator.

    This is how you would manually implement page source logging.
    Compare this with the decorated examples above.
    """
    driver = app_driver["driver"]

    try:
        # Your test code here
        logger.info("Running test without decorator")

        # If this fails, you would need manual page source logging:
        assert "Expected Content" in driver.page_source

    except Exception as e:
        # Manual page source logging (what the decorator does automatically)
        logger.info(f"Test failed: {e}")
        logger.info("Page source for debugging:")
        page_source = driver.page_source
        logger.info(f"Page source length: {len(page_source)}")
        logger.info(f"Page source snippet: {page_source[:500]}...")

        # Re-raise the exception
        raise


# ============================================================================
# USAGE GUIDELINES
# ============================================================================

"""
When to use the decorator:

1. USE the decorator when:
   - You want automatic page source logging on ANY test failure
   - You're writing new tests and want consistent debugging info
   - You have multiple test files that need the same logging behavior
   - You want to reduce boilerplate code in your tests

2. DON'T use the decorator when:
   - You need custom error handling logic
   - You want to log additional information beyond page source
   - You're working with non-WebDriver test frameworks

3. Best practices:
   - Apply the decorator to all UI tests for consistent debugging
   - Use the @page_source_logger() shortcut for app_driver fixtures
   - Use @log_page_source_on_failure(driver_key="custom") for other fixture patterns
   - Keep test functions focused - the decorator handles the debugging aspect

4. Migration guide:
   To migrate existing tests with manual page source logging:

   OLD PATTERN:
   ```python
   def test_example(app_driver, logger):
       try:
           # test code
           assert something
       except Exception as e:
           logger.info("Debugging page source...")
           page_source = app_driver["driver"].page_source
           logger.info(f"Page source: {page_source}")
           raise e
   ```

   NEW PATTERN:
   ```python
   @page_source_logger()
   def test_example(app_driver, logger):
       # test code
       assert something
   ```
"""
