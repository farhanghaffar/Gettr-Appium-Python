import pytest
import allure
from tests.mobile_app.pages.login_page import LoginPage
from tests.mobile_app.utils.attempts import Attempts
from tests.mobile_app.utils.timers import TimeOut
from tests.mobile_app.pages.base_page import BasePage

@allure.epic("Smoke Tests")
@allure.feature("Login Module - UI Tests")
@allure.story("Login Page Load")
@pytest.mark.smoke
@pytest.mark.pre_login
@pytest.mark.stage_1
def test_login_page_loads_successfully(app_driver, logger, platform,env):
    """
    Test Case 1: Verify login page loads successfully
    
    Test Steps:
    1. Launch app and validate instant account signin
    2. Navigate to login with credentials
    3. Verify login page elements are displayed
    4. Verify email and password input fields are present
    5. Verify login button is clickable
    """
    
    driver = app_driver["driver"]
    platform = app_driver["platform"]
    
    # Initialize BasePage with driver, logger, and platform
    BasePage.init_base(driver, logger, platform)
    
    logger.info("🚀 Starting login page load verification test...")
    login_page = LoginPage()
    with allure.step("Initialize login page and wait for login link to be visible"):
        login_page.wait_until_visible_with_retry(login_page.login_link, Attempts.THREE, TimeOut.THREE_SECONDS)
        login_page.handle_alert_if_present(platform)
        logger.info("✅ Login link visible and alert (if any) handled.")

    with allure.step("Validate instant account signin state"):
        login_page.validate_instant_account_signin(platform, env)
        logger.info("✅ Instant account signin validation complete.")

    with allure.step("Navigate to login with credentials"):
        logger.info("📱 Navigating to login with credentials...")
        login_page.click_element(login_page.login_link)
        login_page.click_element(login_page.login_with_email)
        logger.info("✅ Navigated to email login screen.")

    with allure.step("Verify email input field visibility"):
        email_input = login_page.get_element(login_page.email_input)
        assert email_input.is_displayed(), "❌ Email input field not displayed."
        logger.info("✅ Email input field is displayed and interactable.")

    with allure.step("Verify password input field visibility"):
        password_input = login_page.get_element(login_page.password_input)
        assert password_input.is_displayed(), "❌ Password input field not displayed."
        logger.info("✅ Password input field is displayed and interactable.")

    with allure.step("Verify login button visibility and click action"):
        login_button = login_page.get_element(login_page.login_button)
        assert login_button.is_displayed(), "❌ Login button not displayed."
        logger.info("✅ Login button is displayed.")
        login_page.click_element(login_page.login_button)
        logger.info("🖱️ Clicked on the login button to verify responsiveness.")

    logger.info("✅ Login page load verification test completed successfully - All elements are present and functional")
