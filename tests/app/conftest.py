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
import logging
from pathlib import Path
from browserstack_sdk import BrowserStackSdk
from tests.app.drivers.driver_factory import get_driver 
from tests.app.pages.android.login_page import LoginPage
from tests.app.pages.base.base_page import BasePage
log = logging.getLogger("GETTR-Logger")

load_dotenv()

# Initialize BrowserStack SDK
sdk = BrowserStackSdk()

BASE_REPORT_DIR = "reports"
ALLURE_RESULTS_DIR = os.path.join(BASE_REPORT_DIR, "allure-results")
ALLURE_REPORT_DIR = os.path.join(BASE_REPORT_DIR, "allure-report")


def pytest_configure(config):
    # ---- Logging Setup ----
    logger = logging.getLogger("GETTR-Logger")
    logger.setLevel(logging.INFO)

    timestamp = datetime.now().strftime("%Y-%m-%d_%H-%M-%S")
    log_filename = f"reports/logs/test_log_{timestamp}.log"
    os.makedirs(os.path.dirname(log_filename), exist_ok=True)

    file_handler = logging.FileHandler(log_filename)
    file_handler.setLevel(logging.INFO)
    console_handler = logging.StreamHandler()
    console_handler.setLevel(logging.INFO)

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
    return log


def pytest_runtest_setup(item):
    """Called before each test runs"""
    log.info(f"***** Setting RunSetup: {item.name} *****")


def pytest_addoption(parser):
    parser.addoption(
        "--platform",
        action="store",
        default="android",
        help="platform: android, ios, or web",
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


@pytest.fixture(scope="function") 
def app_driver(logger, request, platform, env):
    test_name = request.node.name
    login_needed = request.node.get_closest_marker("requires_login") is not None
    logger.info(
        f"🚀 Starting test '{test_name}' on {platform.upper()} via {env.upper()}"
)
    driver = get_driver(platform=platform, test_name=test_name, env=env) 
    if login_needed:
        login_page = LoginPage(driver=driver, logger=logger)
        login_page.login_user(platform)

    # BrowserStack annotation before yielding
    if env == "browserstack":
        try:
            command = {
                "action": "annotate",
                "arguments": {
                    "data": f"Individual Test Started: {test_name}",
                    "level": "info",
                },
            }
            driver.execute_script(f"browserstack_executor: {json.dumps(command)}")
        except Exception as e:
            logger.warning(f"Failed to mark test start on BrowserStack: {e}")

    # Return dictionary so your test code stays exactly the same
    yield {"driver": driver, "platform": platform, "logger": logger}

    # Proper cleanup for BrowserStack sessions
    try:
        if env == "browserstack":
            # Determine test outcome
            status = "passed"
            reason = "Test completed successfully"

            if hasattr(request.node, "rep_call") and request.node.rep_call.failed:
                status = "failed"
                reason = str(request.node.rep_call.longrepr)[:200]

            # Update session status using BrowserStack executor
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

            logger.info(f"BrowserStack session terminated for test: {test_name}")
    except Exception as e:
        logger.warning(f"Failed to properly terminate BrowserStack session: {e}")

    try:
        logger.info(
            f" ***** Ended test '{test_name}' on {platform.upper()} via {env.upper()} *****"
        )
        driver.quit()
    except Exception as e:
        logger.warning(f"Failed to quit driver: {e}")


def pytest_collection_modifyitems(config, items):
    # Get platform, default to 'ios'
    platform = getattr(config, "platform", "ios")
    for item in items:
        if "android_only" in item.keywords and platform == "ios":
            item.add_marker(pytest.mark.skip(reason="Runs on Android only"))


def load_caps(filename: str):
    path = Path(__file__).parent / "configs" / filename
    with open(path, "r") as f:
        return json.load(f)[0]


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
    platform = request.config.getoption("--platform")
    if platform == "web":
        yield
        return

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


@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):
    outcome = yield
    rep = outcome.get_result()
    setattr(item, f"rep_{rep.when}", rep)

    # Handle test failure logging
    if call.excinfo is not None:  # Test failed
        log.error(f"Test FAILED: {item.name} in {call.when} phase")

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

        if driver:
            # Generate unique identifier with retry count
            retry_count = rep.when if hasattr(rep, "rerun") else 0
            unique_id = f"{item.name}_{retry_count}_{uuid.uuid4().hex[:8]}"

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
    log.info(f"Running: {item.name}")


def pytest_runtest_teardown(item, nextitem):
    """Called after each test completes"""
    log.info(f"***** Setting down: {item.name}, preparing:{nextitem=} *****")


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
        log.info(f"Allure report generated successfully at: {ALLURE_REPORT_DIR}")
    except FileNotFoundError:
        log.info("Allure CLI not installed - skipping report generation")
        log.info(
            "To enable Allure reports, install Allure CLI: https://docs.qameta.io/allure/#_installing_a_commandline"
        )
    except subprocess.TimeoutExpired:
        log.warning("Allure report generation timed out")
    except subprocess.CalledProcessError as e:
        log.warning(f"Allure report generation failed with exit code {e.returncode}")
    except Exception as e:
        log.warning(f"Unexpected error during Allure report generation: {e}")


@pytest.hookimpl(tryfirst=True)
def pytest_sessionstart(session):
    """Before tests start, copy history if available."""
    copy_history()


@pytest.hookimpl(trylast=True)
def pytest_sessionfinish(session, exitstatus):
    """After tests finish, generate report with history."""
    generate_report()

