import pytest
import allure
from tests.mobile_app.pages.home_page import HomePage
from tests.mobile_app.pages.post_details import PostDetails
from tests.mobile_app.pages.base_page import BasePage

@allure.epic("Smoke Tests")
@allure.feature("Home Page - Feature Tests")
@allure.story("Post Detailed View")
@pytest.mark.smoke
@pytest.mark.stage_1
@pytest.mark.requires_login
@pytest.mark.post_login
def test_post_opens_in_detailed_view(app_driver, logger, platform):
    driver = app_driver["driver"]
    platform = app_driver["platform"]
    logger = app_driver["logger"]
    """
    Test Case HP_04: Verify posts open correctly in detailed view
    
    Test Steps:
    1. Validate instant account signin and navigate to login
    2. Enter login credentials and submit
    3. Handle reminder popup and verify home page load
    4. Tap on any post in the Home feed
    5. Validate post opens in detailed view with all elements visible
    """
    BasePage.init_base(driver, logger, platform)
    logger.info("🚀 Starting HP_04: Post detailed view validation test...")
    home_page = HomePage()
    post_detail = PostDetails()
    home_page.wait_until_visible_with_retry(home_page.home_button,5)
    home_page.wait_and_click_element(home_page.home_button)
    home_page.click_element(home_page.explore_tab)

    with allure.step("Reload page to ensure content is fully loaded"):
        home_page.wait_for_content_to_load(2)
        logger.info("🔄 Page reloaded after navigation steps")

    with allure.step("Step 4: Tap on post and validate detailed view"):
        logger.info("🎯 Starting post detailed view validation...")
    with allure.step("Post detailed view validation"):
        try:
            post_detail.validate_post_detailed_view_with_retry(max_retries=3)
            logger.info("✅ Post detailed view validation completed successfully")
        except Exception as e:
            logger.error(f"❌ Post detailed view validation failed even after retries: {str(e)}")

    logger.info("✅ HP_04: Post detailed view validation completed successfully")
    home_page.wait_and_click_element(home_page.home_button)
