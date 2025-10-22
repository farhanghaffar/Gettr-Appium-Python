import pytest
import allure
from tests.mobile_app.pages.home_page import HomePage
from tests.mobile_app.pages.search_page import SearchPage
from tests.mobile_app.utils.attempts import Attempts
from tests.mobile_app.utils.timers import TimeOut


@allure.epic("Smoke Tests")
@allure.feature("Search Module - Feature Tests")
@allure.story("Hashtag Search Workflow")
@pytest.mark.session_2
@pytest.mark.smoke
@pytest.mark.post_login
@pytest.mark.stage_1
@pytest.mark.requires_login
def test_hashtag_search_workflow(app_driver, logger, platform):
    driver = app_driver["driver"]
    platform = app_driver["platform"]
    logger = app_driver["logger"]
    """
    Test Case HP_09: Verify hashtag search workflow with dropdown selection and post interaction

    Test Steps:
    1. User login process
    2. Navigate to search page
    3. Type keyword in search field
    4. Select first hashtag from dropdown options
    5. Verify hashtag appears at top (with case variations)
    6. Click on first post from hashtag results
    7. Validate post detail view
    """

    from tests.mobile_app.pages.base_page import BasePage
    BasePage.init_base(driver, logger, platform)

    logger.info("🚀 Starting hashtag search workflow validation test...")
    home_page = HomePage()
    search_page = SearchPage()
    with allure.step("Wait for home page to load"):
        logger.info("🏠 Waiting for home page to load...")
        home_page.wait_until_visible_with_retry(home_page.home_button, Attempts.THREE, TimeOut.THREE_SECONDS)
        logger.info("✅ Home page loaded successfully")

    with allure.step("Click on Home button"):
        logger.info("🖱️ Clicking on Home button...")
        home_page.wait_and_click_element(home_page.home_button)
        logger.info("✅ Home button clicked successfully")

    with allure.step("Perform hashtag search workflow"):
        keyword = "america"
        logger.info(f"🔍 Starting hashtag search workflow for keyword: '{keyword}'")
        result = search_page.complete_hashtag_search_workflow(keyword)
        logger.info("✅ Hashtag search workflow completed successfully")

    with allure.step("Validate and log search results"):
        logger.info("🧾 Validating hashtag search workflow results...")
        logger.info(f"  - Search keyword: '{keyword}'")
        logger.info(f"  - Selected hashtag: '#{result['hashtag']}'")
        logger.info(f"  - Clicked post: '{result['post_content']}'")
    logger.info("✅ Hashtag search workflow validation completed successfully")

    # home_page.wait_and_click_element(home_page.go_back_from_other_profile)
    # home_page.click_element(home_page.go_back)
    # home_page.wait_and_click_element(home_page.cancel_button)
    # home_page.smart_click(home_page.go_back, home_page.go_back_from_other_profile)
    # home_page.smart_click(home_page.cancel_button, home_page.go_back)
    # home_page.wait_and_click_element(home_page.cancel_button)
    # home_page.wait_and_click_element(home_page.home_button)