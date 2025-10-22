import os
import sys
import time
import pytest
import allure
import logging
import subprocess

from datetime import datetime
from dotenv import load_dotenv
from selenium import webdriver
from selenium.webdriver.chrome.service import Service as ChromeService
from selenium.webdriver.firefox.service import Service as FirefoxService
from selenium.webdriver.edge.service import Service as EdgeService
from webdriver_manager.chrome import ChromeDriverManager
from webdriver_manager.firefox import GeckoDriverManager
from webdriver_manager.microsoft import EdgeChromiumDriverManager

load_dotenv(override=True)  # Load .env file and override existing env vars
sys.path.append(os.path.dirname(os.path.abspath(__file__)))


# ---------------------------
# Utility Functions
# ---------------------------
def create_test_artifact_name(item, extension):
    """Create unique names for test artifacts to handle parallel execution"""
    test_name = item.name.replace("/", "_").replace(":", "_")
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S_%f")  # With milliseconds
    process_id = os.getpid()  # Unique for each parallel process
    return f"{test_name}_{process_id}_{timestamp}.{extension}"


def cleanup_old_artifacts(max_age_hours=24):
    """Clean up artifacts older than specified hours"""
    artifact_dirs = ["screenshots", "videos", "logs"]
    for dir_name in artifact_dirs:
        dir_path = f"reports/web/{dir_name}"
        if os.path.exists(dir_path):
            for file in os.listdir(dir_path):
                file_path = os.path.join(dir_path, file)
                if os.path.isfile(file_path):
                    file_age = datetime.now() - datetime.fromtimestamp(
                        os.path.getctime(file_path)
                    )
                    if file_age.total_seconds() > max_age_hours * 3600:
                        os.remove(file_path)


# ---------------------------
# Logging + Pytest Config
# ---------------------------
def pytest_configure(config):
    cleanup_old_artifacts()

    # ---- Logging Setup ----
    logger = logging.getLogger()
    logger.setLevel(logging.DEBUG)

    timestamp = datetime.now().strftime("%Y-%m-%d_%H-%M-%S")
    process_id = os.getpid()
    log_filename = f"reports/web/logs/test_log_{process_id}_{timestamp}.log"
    os.makedirs(os.path.dirname(log_filename), exist_ok=True)

    file_handler = logging.FileHandler(log_filename)
    file_handler.setLevel(logging.DEBUG)
    formatter = logging.Formatter(
        "%(asctime)s - %(levelname)s - [PID:%(process)d] - %(message)s"
    )
    file_handler.setFormatter(formatter)

    # Remove all existing handlers to avoid duplicate logs and invalid handles
    for handler in logger.handlers[:]:
        logger.removeHandler(handler)

    logger.addHandler(file_handler)

    # Test log message to verify logging works
    logger.info("[pytest_configure] Logging initialized. Log file: %s", log_filename)

    config._metadata = getattr(config, "_metadata", {})
    config._metadata["log_file"] = log_filename

    # ---- HTML Plugin Setup ----
    global pytest_html
    try:
        import pytest_html
    except ImportError:
        pytest_html = None


# ---------------------------


# ---------------------------
# Selenium WebDriver Fixtures
# ---------------------------
def get_webdriver(browser_name: str):
    if browser_name == "chrome":
        from selenium.webdriver.chrome.options import Options

        options = Options()
        # Support custom Chromium/Chrome binary via env var
        chrome_binary = os.environ.get("CHROME_BINARY")
        if chrome_binary:
            options.binary_location = chrome_binary
        # Get driver version from env if set
        chrome_driver_version = os.environ.get("CHROMEDRIVER_VERSION")
        if chrome_driver_version:
            return webdriver.Chrome(
                service=ChromeService(
                    ChromeDriverManager(driver_version=chrome_driver_version).install()
                ),
                options=options,
            )
        else:
            return webdriver.Chrome(
                service=ChromeService(ChromeDriverManager().install()), options=options
            )
    elif browser_name == "firefox":
        return webdriver.Firefox(service=FirefoxService(GeckoDriverManager().install()))
    elif browser_name == "edge":
        return webdriver.Edge(
            service=EdgeService(EdgeChromiumDriverManager().install())
        )
    else:
        raise ValueError(f"Unsupported browser: {browser_name}")


def pytest_addoption(parser):
    parser.addoption(
        "--record-video",
        action="store",
        choices=["none", "all", "failed"],
        default="none",
        help="Video recording: none (default), all, or failed.",
    )
    # parser.addoption(
    #     "--browser",
    #     action="store",
    #     default="chrome",
    #     help="Browser to use: chrome, firefox, or edge"
    # )


# @pytest.fixture(scope="session")
# def browser_name(request):
#     return request.config.getoption("--browser")


# Automatically use video_recorder for all tests if --record-video is not 'none'
@pytest.fixture(scope="function", autouse=True)
def auto_video_recorder(request):
    record_video = request.config.getoption("--record-video")
    # Always start video recorder for 'all' and 'failed' (so we have a video to keep/delete)
    if record_video in ("all", "failed"):
        logging.debug(
            f"[auto_video_recorder] Starting video recorder for test: {request.node.name} (mode: {record_video})"
        )
        request.getfixturevalue("video_recorder")


@pytest.fixture(scope="session")
def driver(browser_name, request):
    driver = get_webdriver(browser_name)
    driver.maximize_window()
    yield driver
    driver.quit()


# ---------------------------
# Report directories
# ---------------------------
@pytest.fixture(scope="session", autouse=True)
def create_report_dirs():
    os.makedirs("reports/web/screenshots", exist_ok=True)
    os.makedirs("reports/web/logs", exist_ok=True)
    os.makedirs("reports/web/videos", exist_ok=True)


# ---------------------------

# Screenshot and Video capture for Selenium + Allure
# ---------------------------


@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):
    outcome = yield
    rep = outcome.get_result()
    setattr(item, f"rep_{rep.when}", rep)

    driver = item.funcargs.get("driver", None)
    # Screenshot on failure
    if rep.when == "call" and rep.failed and driver:
        process_id = os.getpid()
        timestamp = datetime.now().strftime("%Y-%m-%d_%H-%M-%S")
        screenshot_name = f"{item.name}_{process_id}_{timestamp}.png"
        screenshot_path = os.path.join("reports/web/screenshots", screenshot_name)
        try:
            driver.save_screenshot(screenshot_path)
            with open(screenshot_path, "rb") as f:
                allure.attach(
                    f.read(),
                    name=f"Screenshot - {item.name}",
                    attachment_type=allure.attachment_type.PNG,
                )
        except Exception as e:
            logging.error(f"Failed to capture screenshot: {e}")

    # Attach or delete video based on test result and CLI flag
    if rep.when == "teardown":
        video_path = getattr(item, "_video_path", None)
        record_video = item.config.getoption("--record-video")
        keep_video = False
        if record_video == "all":
            keep_video = True
        elif record_video == "failed":
            # Use the result of the call phase, not teardown
            call_rep = getattr(item, "rep_call", None)
            if call_rep and call_rep.failed:
                keep_video = True
        logging.debug(
            f"[makereport] Test: {item.name}, record_video: {record_video}, rep.failed: {rep.failed}, keep_video: {keep_video}, video_path: {video_path}"
        )
        if video_path and os.path.exists(video_path):
            if keep_video:
                try:
                    with open(video_path, "rb") as video_file:
                        allure.attach(
                            video_file.read(),
                            name=f"Video - {item.name}",
                            attachment_type=allure.attachment_type.MP4,
                            extension="mp4",
                        )
                    logging.info(f"[makereport] Attached video for test: {item.name}")
                except Exception as e:
                    logging.error(f"Failed to attach video: {e}")
            else:
                try:
                    os.remove(video_path)
                    logging.info(
                        f"[makereport] Deleted video for passed test: {item.name}"
                    )
                except Exception as e:
                    logging.error(f"Failed to delete video for passed test: {e}")


# Optional: Video recording fixture using ffmpeg (requires ffmpeg installed)
@pytest.fixture(scope="function")
def video_recorder(request):
    """Start screen recording for the test using ffmpeg. Attach video to test item."""
    process_id = os.getpid()
    test_name = request.node.name.replace("/", "_").replace(":", "_")
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S_%f")
    video_dir = "reports/web/videos"
    os.makedirs(video_dir, exist_ok=True)

    video_path = os.path.join(video_dir, f"{test_name}_{process_id}_{timestamp}.mp4")

    # Windows ffmpeg command for screen capture (mp4 output)
    ffmpeg_cmd = [
        "ffmpeg",
        "-y",
        "-f",
        "gdigrab",
        "-framerate",
        "10",
        "-i",
        "desktop",
        "-c:v",
        "libx264",
        "-preset",
        "ultrafast",
        "-pix_fmt",
        "yuv420p",
        "-b:v",
        "2M",
        video_path,
    ]

    proc = subprocess.Popen(
        ffmpeg_cmd,
        stdout=subprocess.DEVNULL,
        stderr=open("ffmpeg.log", "a"),
        stdin=subprocess.PIPE,
    )

    def stop_recording():
        time.sleep(2)  # Let ffmpeg finalize
        try:
            if proc.poll() is None:
                proc.stdin.write(b"q")
                proc.stdin.flush()
                proc.communicate(timeout=10)
        except Exception as e:
            proc.terminate()
            proc.wait()
        # Log ffmpeg process exit code and file status
        exit_code = proc.poll()
        file_exists = os.path.exists(video_path)
        file_size = os.path.getsize(video_path) if file_exists else 0
        logging.info(
            f"[video_recorder] ffmpeg exited with code {exit_code}. Video file: {video_path}, exists: {file_exists}, size: {file_size} bytes"
        )
        if not file_exists or file_size < 1024:
            logging.warning(
                f"[video_recorder] Video file missing or too small: {video_path}"
            )

    request.node._video_path = video_path
    yield
    stop_recording()


# ---------------------------
# Lifecycle Hooks (logging)
# ---------------------------
def pytest_runtest_setup(item):
    process_id = os.getpid()
    logging.info(f"[PID:{process_id}] Setting up: {item.name}")


def pytest_runtest_call(item):
    process_id = os.getpid()
    logging.info(f"[PID:{process_id}] Running: {item.name}")


def pytest_runtest_teardown(item, nextitem):
    process_id = os.getpid()
    logging.info(f"[PID:{process_id}] Tearing down: {item.name}")


def pytest_sessionstart(session):
    process_id = os.getpid()
    logging.info(f"[PID:{process_id}] Web test session started")


def pytest_sessionfinish(session, exitstatus):
    process_id = os.getpid()
    logger = logging.getLogger()
    log_file = session.config._metadata.get("log_file", "Unknown")
    logger.info(f"[PID:{process_id}] Log file saved at: {log_file}")
    logger.info(
        f"[PID:{process_id}] Web test session finished with exit code: {exitstatus}"
    )
