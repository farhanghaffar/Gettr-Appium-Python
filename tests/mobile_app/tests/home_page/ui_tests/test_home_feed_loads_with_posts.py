import pytest
import allure
from tests.mobile_app.pages.home_page import HomePage
from tests.mobile_app.pages.base_page import BasePage

@allure.epic("Smoke Tests")
@allure.feature("Home Page - UI Tests")
@allure.story("Home Page Posts Validation")
@pytest.mark.smoke
@pytest.mark.post_login
@pytest.mark.stage_1
@pytest.mark.requires_login
@pytest.mark.ui
def test_home_feed_loads_with_posts(app_driver, logger, platform):
    driver = app_driver["driver"]
    platform = app_driver["platform"]
    logger = app_driver["logger"]
    """
    Test Case HP_01: Login and validate home feed loads with posts
    
    Test Steps:
    1. Validate instant account signin and navigate to login
    2. Enter login credentials and submit
    3. Handle reminder popup and verify home page load
    4. Validate navigation tabs and buttons
    5. Validate posts elements using provided XPaths
    """

    BasePage.init_base(driver, logger, platform)

    with allure.step("🚀 Starting home page validation test..."):
        logger.info("🚀 Starting home page validation test...")
        home_page = HomePage()
        home_page.wait_until_visible_with_retry(home_page.home_button,5)
        home_page.wait_and_click_element(home_page.home_button)
        home_page.click_element(home_page.explore_tab)

    with allure.step("Step 1: Verify that all main navigation tabs (Explore, Following, and Breaking) are visible on the Home Page"):
        explore_tab = home_page.get_element(home_page.explore_tab)
        assert explore_tab.is_displayed(), "Explore tab is not displayed"

        following_tab = home_page.get_element(home_page.following_tab)
        assert following_tab.is_displayed(), "Following tab is not displayed"

        breaking_tab = home_page.get_element(home_page.breaking_tab)
        assert breaking_tab.is_displayed(), "Breaking tab is not displayed"

        logger.info("✅ All navigation tabs are displayed")

    with allure.step("Step 2: Verify that all bottom navigation buttons (Home, Search, Live, Vision, Notifications, and GCoin) are visible on the Home Page"):
        home_btn = home_page.get_element(home_page.home_button)
        assert home_btn.is_displayed(), "Home button is not displayed"

        search_btn = home_page.get_element(home_page.search_button)
        assert search_btn.is_displayed(), "Search button is not displayed"

        live_btn = home_page.get_element(home_page.live_button)
        assert live_btn.is_displayed(), "Live button is not displayed"

        vision_btn = home_page.get_element(home_page.vision_button)
        assert vision_btn.is_displayed(), "Vision button is not displayed"

        notification_btn = home_page.get_element(home_page.notification_button)
        assert notification_btn.is_displayed(), "Notification button is not displayed"

        gcoin_btn = home_page.get_element(home_page.gcoin_button)
        assert gcoin_btn.is_displayed(), "GCoin button is not displayed"

        logger.info("✅ All bottom navigation buttons are displayed")

    with allure.step("Step 3: Validate side menu avatar button"):
        avatar_btn = home_page.get_element(home_page.avatar_button)
        assert avatar_btn.is_displayed(), "Avatar/side menu button is not displayed"
        logger.info("✅ Side menu avatar button is displayed")

    with allure.step("Step 4: Validate posts elements using your XPaths"):
        validation_result = home_page.validate_posts_elements()
        assert validation_result, "Posts elements validation failed"

    with allure.step("✅ Home page validation completed successfully"):
        logger.info("✅ Home page validation completed successfully")
        home_page.wait_and_click_element(home_page.home_button)
