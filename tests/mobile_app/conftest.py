import os
import shutil
import subprocess
import base64
import time
from datetime import datetime
import allure
from dotenv import load_dotenv
import uuid
import json
import pytest
import requests
import logging
from pathlib import Path
from appium import webdriver
from appium.options.android import UiAutomator2Options
from appium.options.ios import XCUITestOptions
from browserstack_sdk import BrowserStackSdk
from tests.mobile_app.drivers.driver_factory import get_driver
from tests.mobile_app.pages.base_page import BasePage
from tests.mobile_app.pages.login_page import LoginPage
from contextlib import contextmanager

from tests.mobile_app.utils.attempts import Attempts
from tests.mobile_app.utils.timers import TimeOut

log = logging.getLogger("appium-test-logger")

load_dotenv()

# Initialize BrowserStack SDK
sdk = BrowserStackSdk()

BASE_REPORT_DIR = "reports"
ALLURE_RESULTS_DIR = os.path.join(BASE_REPORT_DIR, "allure-results")
ALLURE_REPORT_DIR = os.path.join(BASE_REPORT_DIR, "allure-report")


def pytest_configure(config):
    # ---- Logging Setup ----
    logger = logging.getLogger()
    logger.setLevel(logging.ERROR)

    timestamp = datetime.now().strftime("%Y-%m-%d_%H-%M-%S")
    log_filename = f"reports/logs/test_log_{timestamp}.log"
    os.makedirs(os.path.dirname(log_filename), exist_ok=True)

    file_handler = logging.FileHandler(log_filename)
    file_handler.setLevel(logging.ERROR)
    console_handler = logging.StreamHandler()
    console_handler.setLevel(logging.ERROR)

    formatter = logging.Formatter("%(asctime)s - %(levelname)s - %(message)s")
    file_handler.setFormatter(formatter)
    console_handler.setFormatter(formatter)

    if not logger.hasHandlers():
        logger.addHandler(file_handler)
        logger.addHandler(console_handler)

    config._metadata = getattr(config, "_metadata", {})
    config._metadata["log_file"] = log_filename

    # ---- HTML Plugin Setup ----
    global pytest_html
    try:
        import pytest_html
    except ImportError:
        pytest_html = None


@pytest.fixture(scope="session")
def logger():
    return logging.getLogger("appium-test-logger")


def pytest_runtest_setup(item):
    """Called before each test runs"""
    global _current_test_name
    _current_test_name = item.name

    logging.getLogger("appium-test-logger").info(f"🔧 Setting up: {item.name}")
    log.info(f"***** Setting up: {item.name}")

    # Update BrowserStack session name and mark test start
    env = item.config.getoption("--env")
    if env == "browserstack":
        driver = None

        # Check for function-scoped fixture
        if "app_driver" in item.fixturenames:
            try:
                if hasattr(item, "funcargs") and "app_driver" in item.funcargs:
                    app_driver_fixture = item.funcargs["app_driver"]
                    if app_driver_fixture and "driver" in app_driver_fixture:
                        driver = app_driver_fixture["driver"]
            except Exception:
                pass

        # Check for session-scoped fixture (using global instance since session fixtures aren't in fixturenames)
        elif _session_driver_instance is not None:
            driver = _session_driver_instance

        if driver:
            mark_test_start_on_browserstack(driver, item.name, env)


def mark_test_start_on_browserstack(driver, test_name, env):
    """Mark the start of a test on BrowserStack"""
    if env != "browserstack":
        return
    try:
        max_retries = 3
        for attempt in range(max_retries):
            try:
                command = {
                    "action": "annotate",
                    "arguments": {
                        "data": f"Individual Test Started: {test_name}",
                        "level": "info",
                    },
                }
                log.info(
                    f"mark_test_start_on_browserstack Updating BrowserStack session {test_name}"
                )
                driver.execute_script(f"browserstack_executor: {json.dumps(command)}")
                break
            except Exception as e:
                log.warning(f"Failed to mark test start (attempt {attempt + 1}): {e}")
                if attempt < max_retries - 1:
                    time.sleep(1)
                else:
                    log.error(f"Failed to mark test start after {max_retries} attempts")
    except Exception as e:
        log.warning(f"Failed to mark test start on BrowserStack: {e}")


def pytest_addoption(parser):
    parser.addoption(
        "--platform",
        action="store",
        default="android",
        help="mobile platform: android or ios",
    )
    parser.addoption(
        "--env",
        action="store",
        default="local",  # options: browserstack or local
        help="test environment: browserstack or local",
    )


@pytest.fixture(scope="session")
def platform(request):
    return request.config.getoption("--platform")


@pytest.fixture(scope="session")
def env(request):
    return request.config.getoption("--env")


def mark_failure_on_browser_stack(driver, request, env, test_name=None):
    if env != "browserstack":
        return

    # Use SDK for session status management
    outcome = "passed"
    reason = "All assertions passed"

    # check if test failed
    if hasattr(request.node, "rep_call") and request.node.rep_call.failed:
        outcome = "failed"
        reason = str(request.node.rep_call.longrepr)

    # Use provided test_name or fallback to node name
    name = test_name or request.node.name

    # SDK handles session status automatically, but we can still use executor for custom status
    try:
        status_command = {
            "action": "setSessionStatus",
            "arguments": {"status": outcome, "reason": f"{name}: {reason}"},
        }
        driver.execute_script(f"browserstack_executor: {json.dumps(status_command)}")
    except Exception as e:
        log.warning(f"Failed to update session status with SDK: {e}")


@pytest.fixture(scope="function")
def app_driver(logger, request, platform, env):
    test_name = request.node.name
    login_needed = request.node.get_closest_marker("requires_login") is not None
    logger.info(
        f"🚀 Starting test '{test_name}' on {platform.upper()} via {env.upper()}"
)
    driver = get_driver(platform=platform, test_name=test_name, env=env)
    BasePage.init_base(driver, logger, platform)
    if login_needed:
        login_page = LoginPage()
        login_page.login_user()

    # Return dictionary so your test code stays exactly the same
    yield {"driver": driver, "platform": platform,"logger": logger}

    # Proper cleanup for BrowserStack sessions
    try:
        if env == "browserstack":
            # Determine test outcome
            status = "passed"
            reason = "Test completed successfully"

            if hasattr(request.node, "rep_call") and request.node.rep_call.failed:
                status = "failed"
                reason = str(request.node.rep_call.longrepr)[:200]

            status_command = {
                "action": "setSessionStatus",
                "arguments": {"status": status, "reason": f"{test_name}: {reason}"},
            }
            driver.execute_script(
                f"browserstack_executor: {json.dumps(status_command)}"
            )

            # Add final annotation
            annotation_command = {
                "action": "annotate",
                "arguments": {
                    "data": f"Test {status.upper()}: {test_name} - Session terminating",
                    "level": "info",
                },
            }
            driver.execute_script(
                f"browserstack_executor: {json.dumps(annotation_command)}"
            )

            logger.info(f"✅ BrowserStack session terminated for test: {test_name}")
        else:
            # For non-BrowserStack environments, use the original function
            mark_failure_on_browser_stack(driver, request, env, test_name)
    except Exception as e:
        logger.warning(f"Failed to properly terminate BrowserStack session: {e}")

    try:
        driver.quit()
    except Exception as e:
        logger.warning(f"Failed to quit driver: {e}")

@contextmanager
def base_fixture(session_driver, session_platform, logger, request, env="local"):
    """Login once and reuse session for all tests with session health checking"""

    # Check session health before proceeding
    if not _check_session_health(session_driver, logger, session_platform):
        logger.error("❌ Session is not healthy, cannot proceed with test")
        raise Exception("Session health check failed - session may be crashed")

    BasePage.init_base(session_driver, logger, session_platform)
    login_page = LoginPage()

    try:
        login_page.wait_until_visible_with_retry(login_page.login_link, Attempts.FIVE,TimeOut.TWO_SECONDS)
        needs_login = True
    except Exception:
        needs_login = False
        logger.info("Already logged in, skipping login")

    if needs_login:
        logger.info("Performing login flow")
        login_page.validate_instant_account_signin(session_platform, env)
        login_page.wait_and_click_element(login_page.login_link)
        login_page.click_element(login_page.login_with_email)
        login_page.set_element_text(login_page.email_input, os.getenv("EMAIL_USER"))
        password_input = login_page.get_element(login_page.password_input)
        password_input.click()
        login_page.set_element_text(login_page.password_input, os.getenv("PASSWORD"))
        login_page.click_element(login_page.login_button)
        login_page.wait_and_click_element(login_page.reminder_button)
        login_page.wait_for_content_to_load()
        logger.info("✅ Login completed successfully")

    def teardown():
        try:
            logger.info("Session teardown – performing logout")
            if session_driver.session_id:
                pass
        except Exception as e:
            logger.warning(f"⚠️ Logout during teardown failed: {e}")

    request.addfinalizer(teardown)

    yield {"driver": session_driver, "platform": session_platform, "logger": logger}


@pytest.fixture(scope="session")
def go_live_logged_in_session(
    go_live_session_driver, session_platform, logger, request
):
    """
    Session-scoped fixture to initialize driver, perform login if needed,
    and yield a logged-in session context.
    """
    BasePage.init_base(go_live_session_driver, logger, session_platform)
    login_page = LoginPage()

    try:
        login_page.wait_until_visible_with_retry(login_page.login_link, Attempts.FIVE,TimeOut.THREE_SECONDS)
        needs_login = True
    except Exception:
        needs_login = False
        logger.info("✅ Already logged in, skipping login")

    if needs_login:
        logger.info("⚙️ Performing login flow...")
        login_page.validate_instant_account_signin(session_platform)
        login_page.wait_and_click_element(login_page.login_link)
        login_page.click_element(login_page.login_with_email)
        login_page.set_element_text(
            login_page.email_input, os.getenv("GOLIVE_USERNAME")
        )

        password_input = login_page.get_element(login_page.password_input)
        password_input.click()
        login_page.set_element_text(
            login_page.password_input, os.getenv("GOLIVE_PASSWORD")
        )

        login_page.click_element(login_page.login_button)
        login_page.wait_and_click_element(login_page.reminder_button)
        login_page.wait_for_content_to_load()
        logger.info("✅ Login completed successfully")

    def teardown():
        try:
            logger.info("⚙️ Session teardown – performing logout")
            if go_live_session_driver.session_id:
                # implement logout if required
                pass
        except Exception as e:
            logger.warning(f"⚠️ Logout during teardown failed: {e}")

    request.addfinalizer(teardown)

    yield {
        "driver": go_live_session_driver,
        "platform": session_platform,
        "logger": logger,
    }


@pytest.fixture(scope="function")
def logged_in_session(session_platform, logger, request):
    """Smart session management - reuse healthy sessions, create new after failures"""
    global _force_new_session, _session_driver_instance

    env = request.config.getoption("--env", default="local")

    # Check if we need to create a new session due to previous failure
    if _force_new_session or _session_driver_instance is None:
        if _force_new_session:
            logger.info("🔄 Creating fresh session due to previous test failure")
        else:
            logger.info("🆕 Creating initial session")

        # Create new driver instance
        platform = session_platform
        platform_name = "iOS" if platform == "ios" else "Android"
        at_time = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        session_name = f"GETTR {platform_name} Session"

        from tests.mobile_app.drivers.driver_factory import get_driver

        new_driver = get_driver(platform=platform, test_name=session_name, env=env)
        _session_driver_instance = new_driver
        _force_new_session = False
        logger.info("✅ Fresh session created successfully")
    else:
        logger.info("♻️ Reusing existing healthy session")

    # Use the current session
    with base_fixture(
        _session_driver_instance, session_platform, logger, request, env
    ) as driver:
        yield driver


@pytest.fixture(scope="session")
def logged_in_session_for_ui_tests(
    ui_live_session_driver, session_platform, logger, request, env
):
    """Login once and reuse session for all tests"""
    with base_fixture(
        ui_live_session_driver, session_platform, logger, request, env
    ) as driver:
        yield driver


@pytest.fixture(scope="session")
def logged_in_home_page_session_1(
    home_page_session_driver_1, session_platform, logger, request, env
):
    """Login once and reuse session for all tests"""
    with base_fixture(
        home_page_session_driver_1, session_platform, logger, request, env
    ) as driver:
        yield driver


@pytest.fixture(scope="session")
def logged_in_home_page_session_2(
    home_page_session_driver_2, session_platform, logger, request, env
):
    """Login once and reuse session for all tests"""

    with base_fixture(
        home_page_session_driver_2, session_platform, logger, request, env
    ) as driver:
        yield driver


def pytest_collection_modifyitems(config, items):
    # Get platform, default to 'ios'
    platform = getattr(config, "platform", "ios")
    for item in items:
        if "android_only" in item.keywords and platform == "ios":
            item.add_marker(pytest.mark.skip(reason="Runs on Android only"))


# Global variable to track current test for session-scoped fixtures
_current_test_name = None
_session_driver_instance = None


@pytest.fixture(scope="session")
def session_platform(request):
    """Session-scoped platform fixture"""
    return request.config.getoption("--platform")


@pytest.fixture(scope="session")
def session_driver(platform, env, request):
    """Session-scoped driver fixture with proper test name handling"""
    global _session_driver_instance

    # Use a descriptive session name for the initial driver creation
    platform_name = "iOS" if platform == "ios" else "Android"
    at_time = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    session_name = f"GETTR {platform_name} Test Session"
    log.info(
        f"Longer Session started for {platform_name} via {env.upper()} at {at_time}"
    )

    driver = get_driver(platform=platform, test_name=session_name, env=env)
    _session_driver_instance = driver

    # Track session start time for timeout management
    session_start_time = datetime.now()

    def cleanup_session():
        """Cleanup function to ensure proper session termination"""
        try:
            if env == "browserstack" and driver.session_id:
                # Calculate session duration
                session_duration = datetime.now() - session_start_time
                log.info(f"Session duration: {session_duration}")

                # Mark session as completed with final status using executor
                try:
                    final_status_command = {
                        "action": "setSessionStatus",
                        "arguments": {
                            "status": "completed",
                            "reason": "All tests completed - Session terminated",
                        },
                    }
                    driver.execute_script(
                        f"browserstack_executor: {json.dumps(final_status_command)}"
                    )
                    log.info("Successfully updated final BrowserStack session status")
                except Exception as e:
                    log.warning(
                        f"Failed to update final BrowserStack session status: {e}"
                    )

                # Wait a bit before termination
                time.sleep(2)
        except Exception as e:
            log.warning(f"Failed to update final session status: {e}")

        try:
            driver.quit()
        except Exception as e:
            log.warning(f"Failed to quit driver: {e}")

    # Register cleanup function
    request.addfinalizer(cleanup_session)

    yield driver

    _session_driver_instance = None


@pytest.fixture(scope="session")
def go_live_session_driver(platform, env, request):
    """Session-scoped driver fixture with proper test name handling"""
    global _session_driver_instance

    # Use a descriptive session name for the initial driver creation
    platform_name = "iOS" if platform == "ios" else "Android"
    at_time = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    session_name = f"GETTR {platform_name} Test Session"
    log.info(
        f"Longer Session started for {platform_name} via {env.upper()} at {at_time}"
    )

    driver = get_driver(platform=platform, test_name=session_name, env=env)
    _session_driver_instance = driver

    # Track session start time for timeout management
    session_start_time = datetime.now()

    def cleanup_session():
        """Cleanup function to ensure proper session termination"""
        try:
            if env == "browserstack" and driver.session_id:
                # Calculate session duration
                session_duration = datetime.now() - session_start_time
                log.info(f"Session duration: {session_duration}")

                # Mark session as completed with final status using executor
                try:
                    final_status_command = {
                        "action": "setSessionStatus",
                        "arguments": {
                            "status": "completed",
                            "reason": "All tests completed - Session terminated",
                        },
                    }
                    driver.execute_script(
                        f"browserstack_executor: {json.dumps(final_status_command)}"
                    )
                    log.info("Successfully updated final BrowserStack session status")
                except Exception as e:
                    log.warning(
                        f"Failed to update final BrowserStack session status: {e}"
                    )

                # Wait a bit before termination
                time.sleep(2)
        except Exception as e:
            log.warning(f"Failed to update final session status: {e}")

        try:
            driver.quit()
        except Exception as e:
            log.warning(f"Failed to quit driver: {e}")

    # Register cleanup function
    request.addfinalizer(cleanup_session)

    yield driver

    _session_driver_instance = None


@pytest.fixture(scope="session")
def ui_live_session_driver(platform, env, request):
    """Session-scoped driver fixture with proper test name handling"""
    global _session_driver_instance

    # Use a descriptive session name for the initial driver creation
    platform_name = "iOS" if platform == "ios" else "Android"
    at_time = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    session_name = f"GETTR {platform_name} Test Session"
    log.info(
        f"Longer Session started for {platform_name} via {env.upper()} at {at_time}"
    )

    driver = get_driver(platform=platform, test_name=session_name, env=env)
    _session_driver_instance = driver

    # Track session start time for timeout management
    session_start_time = datetime.now()

    def cleanup_session():
        """Cleanup function to ensure proper session termination"""
        try:
            if env == "browserstack" and driver.session_id:
                # Calculate session duration
                session_duration = datetime.now() - session_start_time
                log.info(f"Session duration: {session_duration}")

                # Mark session as completed with final status using executor
                try:
                    final_status_command = {
                        "action": "setSessionStatus",
                        "arguments": {
                            "status": "completed",
                            "reason": "All tests completed - Session terminated",
                        },
                    }
                    driver.execute_script(
                        f"browserstack_executor: {json.dumps(final_status_command)}"
                    )
                    log.info("Successfully updated final BrowserStack session status")
                except Exception as e:
                    log.warning(
                        f"Failed to update final BrowserStack session status: {e}"
                    )

                # Wait a bit before termination
                time.sleep(2)
        except Exception as e:
            log.warning(f"Failed to update final session status: {e}")

        try:
            driver.quit()
        except Exception as e:
            log.warning(f"Failed to quit driver: {e}")

    # Register cleanup function
    request.addfinalizer(cleanup_session)

    yield driver

    _session_driver_instance = None


# def _check_session_health(driver, logger):
#     """Check if the session is still alive and functional"""
#     try:
#         # Try to get current activity or page source as a health check
#         driver.current_activity
#         return True
#     except Exception as e:
#         logger.warning(f"Session health check failed: {e}")
#         return False


def _check_session_health(driver, logger, platform):
    """Check if the session is still alive and functional"""
    try:
        if platform.lower() == "android":
            # Check current activity
            _ = driver.current_activity
        else:
            # On iOS, use page_source as a lightweight health check
            _ = driver.page_source
        return True
    except Exception as e:
        logger.warning(f"⚠️ Session health check failed: {e}")
        return False


def _create_new_session(platform, env, session_name, logger):
    """Create a new driver session"""
    try:
        logger.info(f"Creating new session: {session_name}")
        driver = get_driver(platform=platform, test_name=session_name, env=env)
        logger.info(f"✅ New session created successfully: {driver.session_id}")
        return driver
    except Exception as e:
        logger.error(f"❌ Failed to create new session: {e}")
        raise

@pytest.fixture(scope="session")
def home_page_session_driver_1(platform, env, request):
    """Session-scoped driver fixture with failure-aware session management"""
    global _session_driver_instance, _force_new_session

    platform_name = "iOS" if platform == "ios" else "Android"
    at_time = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    session_name = f"GETTR {platform_name} Test Session 1"
    log.info(
        f"📱 Longer Session started for {platform_name} via {env.upper()} at {at_time}"
    )

    # 🍏 iOS → always start fresh session (skip reuse/health check)
    if platform.lower() == "ios":
        log.info("🍏 iOS detected → skipping session reuse and creating new session")
        driver = _create_new_session(platform, env, session_name, log)
        _session_driver_instance = driver

        # Cleanup
        request.addfinalizer(lambda: driver.quit())
        yield driver
        return

    # 🤖 Android → check if we need fresh session (failure flag or unhealthy session)
    need_fresh_session = False

    # Check failure flag first (same as health check approach)
    if _force_new_session:
        log.info("🔄 Force new session flag is set - will create fresh session")
        need_fresh_session = True
        _force_new_session = False  # Reset flag after checking

        # Clean up existing session
        if _session_driver_instance:
            try:
                _session_driver_instance.quit()
                log.info("🗑️ Cleaned up existing session due to failure flag")
            except Exception as e:
                log.warning(f"Failed to cleanup existing session: {e}")
            _session_driver_instance = None

    # Check session health if we have an existing session and no failure flag
    elif _session_driver_instance:
        if _check_session_health(_session_driver_instance, log, platform):
            log.info("♻️ Reusing existing healthy Android session")
            yield _session_driver_instance
            return
        else:
            log.warning("💀 Existing Android session is dead, creating new session")
            need_fresh_session = True
            try:
                _session_driver_instance.quit()
            except Exception as e:
                log.warning(f"Failed to quit dead session: {e}")
            _session_driver_instance = None
    else:
        # No existing session
        need_fresh_session = True

    # Create new session if needed
    if need_fresh_session or _session_driver_instance is None:
        driver = _create_new_session(platform, env, session_name, log)
        _session_driver_instance = driver
    else:
        driver = _session_driver_instance

    # Track session start time for timeout management
    session_start_time = datetime.now()

    def cleanup_session():
        """Cleanup function to ensure proper session termination"""
        try:
            if env == "browserstack" and driver.session_id:
                # Calculate session duration
                session_duration = datetime.now() - session_start_time
                log.info(f"Session duration: {session_duration}")

                # Mark session as completed with final status using executor
                try:
                    final_status_command = {
                        "action": "setSessionStatus",
                        "arguments": {
                            "status": "completed",
                            "reason": "All tests completed - Session terminated",
                        },
                    }
                    driver.execute_script(
                        f"browserstack_executor: {json.dumps(final_status_command)}"
                    )
                    log.info("Successfully updated final BrowserStack session status")
                except Exception as e:
                    log.warning(
                        f"Failed to update final BrowserStack session status: {e}"
                    )

                # Wait a bit before termination
                time.sleep(2)
        except Exception as e:
            log.warning(f"Failed to update final session status: {e}")

        try:
            driver.quit()
        except Exception as e:
            log.warning(f"Failed to quit driver: {e}")

    # Register cleanup function
    request.addfinalizer(cleanup_session)

    yield driver

    _session_driver_instance = None


@pytest.fixture(scope="session")
def home_page_session_driver_2(platform, env, request):
    """Session-scoped driver fixture with failure-aware session management"""
    global _session_driver_instance, _force_new_session

    platform_name = "iOS" if platform == "ios" else "Android"
    at_time = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    session_name = f"GETTR {platform_name} Test Session 2"
    log.info(
        f"📱 Longer Session started for {platform_name} via {env.upper()} at {at_time}"
    )

    # 🍏 iOS → always start fresh session (skip reuse/health check)
    if platform.lower() == "ios":
        log.info("🍏 iOS detected → skipping session reuse and creating new session")
        driver = _create_new_session(platform, env, session_name, log)
        _session_driver_instance = driver

        # Cleanup
        request.addfinalizer(lambda: driver.quit())
        yield driver
        return

    # 🤖 Android → check if we need fresh session (failure flag or unhealthy session)
    need_fresh_session = False

    # Check failure flag first (same as health check approach)
    if _force_new_session:
        log.info("🔄 Force new session flag is set - will create fresh session")
        need_fresh_session = True
        _force_new_session = False  # Reset flag after checking

        # Clean up existing session
        if _session_driver_instance:
            try:
                _session_driver_instance.quit()
                log.info("🗑️ Cleaned up existing session due to failure flag")
            except Exception as e:
                log.warning(f"Failed to cleanup existing session: {e}")
            _session_driver_instance = None

    # Check session health if we have an existing session and no failure flag
    elif _session_driver_instance:
        if _check_session_health(_session_driver_instance, log, platform):
            log.info("♻️ Reusing existing healthy Android session")
            yield _session_driver_instance
            return
        else:
            log.warning("💀 Existing Android session is dead, creating new session")
            need_fresh_session = True
            try:
                _session_driver_instance.quit()
            except Exception as e:
                log.warning(f"Failed to quit dead session: {e}")
            _session_driver_instance = None
    else:
        # No existing session
        need_fresh_session = True

    # Create new session if needed
    if need_fresh_session or _session_driver_instance is None:
        driver = _create_new_session(platform, env, session_name, log)
        _session_driver_instance = driver
    else:
        driver = _session_driver_instance

    # Track session start time for timeout management
    session_start_time = datetime.now()

    def cleanup_session():
        """Cleanup function to ensure proper session termination"""
        try:
            if env == "browserstack" and driver.session_id:
                # Calculate session duration
                session_duration = datetime.now() - session_start_time
                log.info(f"Session duration: {session_duration}")

                # Mark session as completed with final status using executor
                try:
                    final_status_command = {
                        "action": "setSessionStatus",
                        "arguments": {
                            "status": "completed",
                            "reason": "All tests completed - Session terminated",
                        },
                    }
                    driver.execute_script(
                        f"browserstack_executor: {json.dumps(final_status_command)}"
                    )
                    log.info("Successfully updated final BrowserStack session status")
                except Exception as e:
                    log.warning(
                        f"Failed to update final BrowserStack session status: {e}"
                    )

                # Wait a bit before termination
                time.sleep(2)
        except Exception as e:
            log.warning(f"Failed to update final session status: {e}")

        try:
            driver.quit()
        except Exception as e:
            log.warning(f"Failed to quit driver: {e}")

    # Register cleanup function
    request.addfinalizer(cleanup_session)

    yield driver

    _session_driver_instance = None


@pytest.fixture(scope="session")
def post_side_menu_driver(platform, env, request):
    """Session-scoped driver fixture with proper test name handling"""
    global _session_driver_instance

    # Use a descriptive session name for the initial driver creation
    platform_name = "iOS" if platform == "ios" else "Android"
    at_time = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    session_name = f"GETTR {platform_name} Test Session"
    log.info(
        f"Longer Session started for {platform_name} via {env.upper()} at {at_time}"
    )

    driver = get_driver(platform=platform, test_name=session_name, env=env)
    _session_driver_instance = driver

    # Track session start time for timeout management
    session_start_time = datetime.now()

    def cleanup_session():
        """Cleanup function to ensure proper session termination"""
        try:
            if env == "browserstack" and driver.session_id:
                # Calculate session duration
                session_duration = datetime.now() - session_start_time
                log.info(f"Session duration: {session_duration}")

                # Mark session as completed with final status using executor
                try:
                    final_status_command = {
                        "action": "setSessionStatus",
                        "arguments": {
                            "status": "completed",
                            "reason": "All tests completed - Session terminated",
                        },
                    }
                    driver.execute_script(
                        f"browserstack_executor: {json.dumps(final_status_command)}"
                    )
                    log.info("Successfully updated final BrowserStack session status")
                except Exception as e:
                    log.warning(
                        f"Failed to update final BrowserStack session status: {e}"
                    )

                # Wait a bit before termination
                time.sleep(2)
        except Exception as e:
            log.warning(f"Failed to update final session status: {e}")

        try:
            driver.quit()
        except Exception as e:
            log.warning(f"Failed to quit driver: {e}")

    # Register cleanup function
    request.addfinalizer(cleanup_session)

    yield driver

    _session_driver_instance = None


def load_caps(filename: str):
    path = Path(__file__).parent / "configs" / filename
    with open(path, "r") as f:
        return json.load(f)[0]


@pytest.fixture(scope="function")
def app_driver_old_build(request, platform, env):
    test_name = request.node.name

    old_app_path = (
        "apps/gettr-1.62.5.ipa" if platform == "ios" else "apps/gettr-1.62.5.apk"
    )

    driver = get_driver(platform=platform, test_name=test_name, env=env)
    yield {"driver": driver, "platform": platform}

    # Proper cleanup for BrowserStack sessions
    try:
        if env == "browserstack":
            # Determine test outcome
            status = "passed"
            reason = "Test completed successfully"

            if hasattr(request.node, "rep_call") and request.node.rep_call.failed:
                status = "failed"
                reason = str(request.node.rep_call.longrepr)[:200]

            # Mark test completion
            status_command = {
                "action": "setSessionStatus",
                "arguments": {"status": status, "reason": f"{test_name}: {reason}"},
            }
            driver.execute_script(
                f"browserstack_executor: {json.dumps(status_command)}"
            )
    except Exception as e:
        log.warning(f"Failed to properly terminate BrowserStack session: {e}")

    try:
        driver.quit()
    except Exception as e:
        log.warning(f"Failed to quit driver: {e}")


@pytest.fixture(scope="function")
def driver_with_old_build(platform):
    """Fixture to start driver with older app version"""
    base_dir = Path(__file__).resolve().parent.parent  # Root project directory
    caps_path = base_dir / "mobile_app" / "configs" / f"{platform}_caps.json"

    with open(caps_path) as f:
        caps = json.load(f)

    # Override with old build path
    apps_dir = base_dir / "mobile_app" / "apps"
    if platform == "android":
        old_app = apps_dir / "gettr-1.62.5.apk"
        caps["appium:app"] = str(old_app)
        options = UiAutomator2Options().load_capabilities(caps)
    else:
        old_app = apps_dir / "gettr-1.62.5.ipa"
        caps["appium:app"] = str(old_app)
        options = XCUITestOptions().load_capabilities(caps)

    driver = webdriver.Remote("http://127.0.0.1:4723/wd/hub", options=options)
    yield driver
    driver.quit()


@pytest.fixture(scope="session", autouse=True)
def create_report_dirs():
    os.makedirs("reports/screenshots", exist_ok=True)
    os.makedirs("reports/logs", exist_ok=True)


@pytest.fixture(scope="function", autouse=True)
def record_video(request):
    """
    Records video for all tests but only attaches to Allure report for failed tests.
    Videos for passed tests are automatically deleted to save storage space.
    """
    driver = None
    if "app_driver" in request.fixturenames:
        driver = request.getfixturevalue("app_driver").get("driver", None)
    elif "session_driver" in request.fixturenames:
        driver = request.getfixturevalue("session_driver")
    _env = request.config.getoption("--env")
    is_browser_stack = _env == "browserstack"

    if driver is None or is_browser_stack:
        yield
        return

    # Generate unique test identifier with retry count
    test_name = request.node.name.replace("/", "_").replace(":", "_")
    retry_count = (
        request.node.execution_count if hasattr(request.node, "execution_count") else 0
    )
    unique_id = f"{test_name}_{retry_count}_{uuid.uuid4().hex[:8]}"

    video_folder = "reports/videos"
    os.makedirs(video_folder, exist_ok=True)

    driver.start_recording_screen()
    yield

    video_raw = driver.stop_recording_screen()
    video_file = os.path.join(video_folder, f"{unique_id}.mp4")

    with open(video_file, "wb") as f:
        f.write(base64.b64decode(video_raw))

    # Store video path with unique identifier
    request.node._video_path = video_file
    request.node._video_name = unique_id


def update_browserstack_status(session_id, status, reason=""):
    """Update test status on BrowserStack"""
    # Use app-automate endpoint for Appium tests
    url = f"https://api.browserstack.com/app-automate/sessions/{session_id}.json"
    data = {"status": status, "reason": reason}

    try:
        response = requests.put(
            url,
            json=data,
            auth=(
                os.getenv("BROWSERSTACK_USERNAME"),
                os.getenv("BROWSERSTACK_ACCESS_KEY"),
            ),
            timeout=10,
        )
        return response.status_code == 200
    except Exception as e:
        log.warning(f"Error updating BrowserStack status: {e}")
        return False


def update_test_name_on_browserstack(driver, test_name, env):
    """Update the test name on BrowserStack for better tracking"""
    if env != "browserstack":
        return
    try:
        session_id = driver.session_id
        if not session_id:
            log.warning("No session ID available for BrowserStack update")
            return

        # Wait a bit for session to be fully established
        time.sleep(2)

        # Update session name using BrowserStack executor with retry
        log.info(
            f"Updating BrowserStack session name to: {test_name} for session: {session_id}"
        )
        max_retries = 3
        for attempt in range(max_retries):
            try:
                command = {"action": "setSessionName", "arguments": {"name": test_name}}
                driver.execute_script(f"browserstack_executor: {json.dumps(command)}")
                log.info(f"Successfully sent setSessionName command for: {test_name}")
                break
            except Exception as e:
                log.warning(
                    f"Failed to update session name (attempt {attempt + 1}): {e}"
                )
                if attempt < max_retries - 1:
                    time.sleep(1)
                else:
                    log.error(
                        f"Failed to update BrowserStack session name after {max_retries} attempts"
                    )

        # Also add a step marker for better tracking with retry
        for attempt in range(max_retries):
            log.info("Also add a step marker for better tracking with retry")
            try:
                annotation_command = {
                    "action": "annotate",
                    "arguments": {
                        "data": f"Starting Individual Test: {test_name}",
                        "level": "info",
                    },
                }
                driver.execute_script(
                    f"browserstack_executor: {json.dumps(annotation_command)}"
                )
                break
            except Exception as e:
                log.warning(
                    f"Failed to add start annotation (attempt {attempt + 1}): {e}"
                )
                if attempt < max_retries - 1:
                    time.sleep(1)
                else:
                    log.error(
                        f"Failed to add start annotation after {max_retries} attempts"
                    )
    except Exception as e:
        log.warning(f"Failed to update test name on BrowserStack: {e}")
        import traceback

        log.warning(f"Traceback: {traceback.format_exc()}")


def mark_test_end_on_browserstack(driver, test_name, status, reason, env):
    """Mark the end of a test on BrowserStack"""
    if env != "browserstack":
        return
    try:
        session_id = driver.session_id
        if not session_id:
            log.warning("No session ID available for BrowserStack status update")
            return

        log.info(
            f"mark_test_end_on_browserstack Updating BrowserStack session status to: {status}"
        )
        max_retries = 3
        for attempt in range(max_retries):
            try:
                status_command = {
                    "action": "setSessionStatus",
                    "arguments": {"status": status, "reason": f"{test_name}: {reason}"},
                }
                driver.execute_script(
                    f"browserstack_executor: {json.dumps(status_command)}"
                )
                log.info(
                    f"Successfully updated BrowserStack session status to: {status}"
                )
                break
            except Exception as e:
                log.warning(
                    f"Failed to update session status (attempt {attempt + 1}): {e}"
                )
                if attempt < max_retries - 1:
                    time.sleep(1)
                else:
                    log.error(
                        f"Failed to update BrowserStack session status after {max_retries} attempts"
                    )

    except Exception as e:
        log.warning(f"Failed to mark test end on BrowserStack: {e}")


@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):
    outcome = yield
    rep = outcome.get_result()
    setattr(item, f"rep_{rep.when}", rep)

    # KILL SESSION ON ANY TEST FAILURE
    global _force_new_session, _session_driver_instance
    if call.excinfo is not None:  # Test failed
        logger = logging.getLogger("appium-test-logger")
        logger.error(
            f"❌ Test FAILED: {item.name} in {call.when} phase - KILLING SESSION"
        )

        # Immediately kill the current session
        if _session_driver_instance:
            try:
                _session_driver_instance.quit()
                logger.info("🗑️ Killed corrupted session immediately")
            except:
                pass  # Ignore errors when killing dead session
            _session_driver_instance = None

        # Force new session for next test
        _force_new_session = True
        logger.info("🔄 NEXT TEST WILL GET COMPLETELY FRESH SESSION")

    # Take screenshot for every test (pass or fail) during test execution phase
    if rep.when == "call":
        # Get driver from either app_driver or logged_in_session fixtures
        driver = None
        env = item.config.getoption("--env")

        # Check for app_driver fixture
        if "app_driver" in item.funcargs:
            app_driver_fixture = item.funcargs["app_driver"]
            if app_driver_fixture and "driver" in app_driver_fixture:
                driver = app_driver_fixture["driver"]

        # Check for session-scoped fixture (using global instance)
        elif _session_driver_instance is not None:
            driver = _session_driver_instance
            # Update test name for session-scoped tests
            update_test_name_on_browserstack(driver, item.name, env)

        if driver:
            # Generate unique identifier with retry count
            retry_count = rep.when if hasattr(rep, "rerun") else 0
            unique_id = f"{item.name}_{retry_count}_{uuid.uuid4().hex[:8]}"
            session_id = driver.session_id
            status = "passed" if rep.passed else "failed"
            reason = str(rep.longrepr) if rep.failed else "Test completed successfully"

            # For session-scoped tests, don't update session status here - it's done in teardown
            # For function-scoped tests, update status immediately
            if env == "browserstack" and "app_driver" in item.funcargs:
                try:
                    status_command = {
                        "action": "setSessionStatus",
                        "arguments": {
                            "status": status,
                            "reason": f"{item.name}: {reason}",
                        },
                    }
                    driver.execute_script(
                        f"browserstack_executor: {json.dumps(status_command)}"
                    )
                except Exception as e:
                    log.warning(f"Failed to update BrowserStack status: {e}")

            timestamp = datetime.now().strftime("%Y-%m-%d_%H-%M-%S")
            screenshot_name = f"{unique_id}_{timestamp}.png"
            screenshot_path = os.path.join("reports/screenshots", screenshot_name)

            # Capture screenshot for all tests
            try:
                driver.save_screenshot(screenshot_path)

                # Attach to Allure report with attempt info
                attempt_info = (
                    f" (Attempt {retry_count + 1})" if retry_count > 0 else ""
                )
                with open(screenshot_path, "rb") as f:
                    allure.attach(
                        f.read(),
                        name=f"Screenshot - {item.name}{attempt_info}",
                        attachment_type=allure.attachment_type.PNG,
                    )
            except Exception as e:
                log.warning(f"Failed to capture screenshot: {e}")

    # Attach video only for failed tests after teardown
    if rep.when == "teardown":
        video_path = getattr(item, "_video_path", None)
        video_name = getattr(item, "_video_name", item.name)

        # Check if test failed by looking at the call phase result
        test_failed = hasattr(item, "rep_call") and item.rep_call.failed

        if video_path and os.path.exists(video_path):
            if test_failed:
                try:
                    # Include attempt info in video attachment name
                    retry_count = rep.when if hasattr(rep, "rerun") else 0
                    attempt_info = (
                        f" (Attempt {retry_count + 1})" if retry_count > 0 else ""
                    )

                    with open(video_path, "rb") as video_file:
                        allure.attach(
                            video_file.read(),
                            name=f"Video - {item.name}{attempt_info}",
                            attachment_type=allure.attachment_type.MP4,
                            extension="mp4",
                        )
                    log.info(
                        f"Video attached to Allure report for failed test: {item.name}"
                    )
                except Exception as e:
                    logging.error(f"Failed to attach video: {e}")
            else:
                # For passed tests, delete the video file to save space
                try:
                    os.remove(video_path)
                    log.info(
                        f"Video deleted for passed test: {item.name} (space optimization)"
                    )
                except Exception as e:
                    log.warning(f"Failed to delete video for passed test: {e}")


def pytest_runtest_call(item):
    """Called when each test runs"""
    logging.getLogger("appium-test-logger").info(f"🚀 Running: {item.name}")


def pytest_runtest_teardown(item, nextitem):
    """Called after each test completes"""
    global _current_test_name
    logging.getLogger("appium-test-logger").info(f"🧹 Tearing down: {item.name}")
    log.info(f"***** Setting down: {item.name}")

    # Mark test completion on BrowserStack
    env = item.config.getoption("--env")
    if env == "browserstack":
        driver = None

        # Get driver from appropriate fixture
        if "app_driver" in item.fixturenames:
            try:
                if hasattr(item, "funcargs") and "app_driver" in item.funcargs:
                    app_driver_fixture = item.funcargs["app_driver"]
                    if app_driver_fixture and "driver" in app_driver_fixture:
                        driver = app_driver_fixture["driver"]
            except Exception:
                pass
        elif _session_driver_instance is not None:
            driver = _session_driver_instance

        if driver:
            # Determine test outcome
            status = "passed"
            reason = "Test completed successfully"

            if hasattr(item, "rep_call") and item.rep_call.failed:
                status = "failed"
                reason = str(item.rep_call.longrepr)[:200]  # Limit reason length

            mark_test_end_on_browserstack(driver, item.name, status, reason, env)

    # Reset current test name
    _current_test_name = None


def pytest_sessionstart(session):
    logging.getLogger("appium-test-logger").info("🧪 Test session started")


def pytest_sessionfinish(session, exitstatus):
    logger = logging.getLogger("appium-test-logger")
    log_file = session.config._metadata.get("log_file", "Unknown")
    logger.info(f"📝 Log file saved at: {log_file}")
    logger.info(f"✅ Test session finished with exit code: {exitstatus}")


def copy_history():
    history_src = os.path.join(ALLURE_REPORT_DIR, "history")
    history_dst = os.path.join(ALLURE_RESULTS_DIR, "history")
    if os.path.exists(history_src):
        shutil.copytree(history_src, history_dst, dirs_exist_ok=True)


def generate_report():
    """Generate Allure report if Allure CLI is available"""
    try:
        # Check if allure command is available
        result = subprocess.run(
            ["allure", "--version"], capture_output=True, text=True, timeout=10
        )
        if result.returncode != 0:
            raise FileNotFoundError("Allure CLI not found")

        # Generate the report
        subprocess.run(
            [
                "allure",
                "generate",
                ALLURE_RESULTS_DIR,
                "--clean",
                "-o",
                ALLURE_REPORT_DIR,
            ],
            check=True,
            timeout=60,
        )
        logging.getLogger("appium-test-logger").info(
            f"✅ Allure report generated successfully at: {ALLURE_REPORT_DIR}"
        )
    except FileNotFoundError:
        logging.getLogger("appium-test-logger").info(
            "ℹ️ Allure CLI not installed - skipping report generation"
        )
        logging.getLogger("appium-test-logger").info(
            "💡 To enable Allure reports, install Allure CLI: https://docs.qameta.io/allure/#_installing_a_commandline"
        )
    except subprocess.TimeoutExpired:
        logging.getLogger("appium-test-logger").warning(
            "⚠️ Allure report generation timed out"
        )
    except subprocess.CalledProcessError as e:
        logging.getLogger("appium-test-logger").warning(
            f"⚠️ Allure report generation failed with exit code {e.returncode}"
        )
    except Exception as e:
        logging.getLogger("appium-test-logger").warning(
            f"⚠️ Unexpected error during Allure report generation: {e}"
        )


@pytest.hookimpl(tryfirst=True)
def pytest_sessionstart(session):
    """Before tests start, copy history if available."""
    copy_history()


@pytest.hookimpl(trylast=True)
def pytest_sessionfinish(session, exitstatus):
    """After tests finish, generate report with history."""
    generate_report()
