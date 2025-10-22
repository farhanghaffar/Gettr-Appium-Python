import pytest
import allure
from tests.mobile_app.pages.home_page import HomePage
from tests.mobile_app.pages.base_page import BasePage
@allure.epic("Smoke Tests")
@allure.feature("Home Page - UI Tests")
@allure.story("Breaking Feed UI Functionality")
@pytest.mark.ui
@pytest.mark.stage_1
@pytest.mark.requires_login
@pytest.mark.browserstack
def test_validate_breaking_tab_ui_elements(app_driver, logger, platform):
    driver = app_driver["driver"]
    platform = app_driver["platform"]
    logger = app_driver["logger"]
    BasePage.init_base(driver, logger, platform)
    home_page = HomePage()
    with allure.step("Step 1: Navigate to Home"):
        logger.info("⚙️ Navigating to Home page and waiting for content to load...")
        home_page.wait_until_visible_with_retry(home_page.home_button, 5)
        home_page.wait_and_click_element(home_page.home_button)
        home_page.wait_and_click_element(home_page.breaking_tab)
        home_page.wait_for_content_to_load(3)
        logger.info("✅ Home page loaded successfully")

    with allure.step("Start Breaking tab validation"):
        home_page.validate_home_tab_ui(tab_name="Breaking")
        logger.info("✅ Completed UI validation for the 'Breaking' tab")

    with allure.step("Final log to indicate end of test"):
        logger.info("🎉 'Breaking' tab UI validation test completed successfully")
        home_page.wait_and_click_element(home_page.home_button)