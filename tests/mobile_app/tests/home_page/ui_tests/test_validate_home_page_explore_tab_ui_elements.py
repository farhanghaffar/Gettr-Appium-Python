import pytest
import allure
from tests.mobile_app.pages.home_page import HomePage
from tests.mobile_app.pages.base_page import BasePage
@allure.epic("Smoke Tests")
@allure.feature("Home Page - UI Tests")
@allure.story("Explore Feed UI Functionality")
@pytest.mark.ui
@pytest.mark.stage_1
@pytest.mark.requires_login
@pytest.mark.browserstack
# @pytest.mark.order(16)
def test_validate_home_page_ui_elements(app_driver, logger, platform):
    driver = app_driver["driver"]
    platform = app_driver["platform"]
    logger = app_driver["logger"]
    BasePage.init_base(driver, logger, platform)
    with allure.step("🚀 Starting home page ui complete validation..."):
        logger.info("🚀 Starting home page ui complete validation...")
        home_page = HomePage()
        home_page.wait_until_visible_with_retry(home_page.home_button, 5)
        home_page.wait_and_click_element(home_page.home_button)
        home_page.wait_for_content_to_load(3)

    with allure.step("Step 1: Validate Top Header Elements"):
        logger.info("⚙️ Starting validation of top header elements...")
        home_page._validate_top_header_elements()
        logger.info("✅ Completed validation of top header elements")

    with allure.step("Step 2: Validate Context Menu Options"):
        logger.info("⚙️ Starting validation of context menu options...")
        options_validated = home_page._validate_context_menu_options("Explore")
        logger.info(f"✅ Completed validation of context menu options → {options_validated}/5 found")

    with allure.step("Step 3: Validate Post Action Buttons"):
        logger.info("⚙️ Starting validation of post action buttons...")
        home_page.validate_post_action_buttons()
        logger.info("✅ Completed validation of post action buttons")

    with allure.step("Step 4: Validate Post Elements"):
        logger.info("⚙️ Starting validation of posts present on home page...")
        validation_result = home_page._validate_posts_elements()
        assert validation_result, "❌ Posts elements validation failed"
        logger.info("✅ Completed validation of posts present on home page")

    with allure.step("Step 5: Validate Explore Tags"):
        logger.info("⚙️ Navigating to Explore section and validating trending tags...")
        tag_elements = home_page.navigate_to_explore_and_validate_tags()
        home_page.validate_tags_visibility(tag_elements)
        logger.info("✅ Completed validation of trending tags on Explore")

    with allure.step("Step 6: Validate Bottom Navigation Elements"):
        logger.info("⚙️ Starting validation of bottom navigation elements...")
        home_page._validate_bottom_nav_elements()
        logger.info("✅ Completed validation of bottom navigation elements")

    with allure.step("Final Confirmation"):
        logger.info("🎉 Home page validation flow completed successfully")
        home_page.wait_and_click_element(home_page.home_button)



