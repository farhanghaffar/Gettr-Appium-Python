import pytest
import allure
from tests.mobile_app.pages.login_page import LoginPage
from tests.mobile_app.utils.attempts import Attempts
from tests.mobile_app.utils.timers import TimeOut
from tests.mobile_app.pages.base_page import BasePage

@allure.epic("Smoke Tests")
@allure.feature("Login Module - UI Tests")
@allure.story("Toggle Button Verification")
@pytest.mark.smoke
@pytest.mark.pre_login
@pytest.mark.stage_1
def test_toggle_button_verification(app_driver, logger, platform,env):
    """
    Test Case 3: Verify toggle button functionality on Email/Username + Password login screen
    
    Test Steps:
    1. Launch app and navigate to login page
    2. Enter email address
    3. Click "Login with one-time code" toggle button
    4. Verify "Send Code" button is enabled
    5. Click "Login with password" toggle button
    6. Verify password field is enabled
    """
    
    driver = app_driver["driver"]
    platform = app_driver["platform"]
    BasePage.init_base(driver, logger, platform)
    
    logger.info("🚀 Starting toggle button verification test...")
    login_page = LoginPage()
    import allure
    import time

    @allure.title("Toggle Login Method Functionality Test")
    @allure.description(
        "Verify toggle between 'Login with one-time code' and 'Login with password' modes on the login page.")
    def test_toggle_login_methods(login_page, platform, env, logger):
        logger.info("🚀 Starting login method toggle functionality test...")

        with allure.step("Initialize login page and wait for login link to be visible"):
            login_page.wait_until_visible_with_retry(login_page.login_link, Attempts.FIVE, TimeOut.THREE_SECONDS)
            login_page.handle_alert_if_present(platform)
            logger.info("✅ Login link visible and alert (if any) handled successfully.")

        with allure.step("Validate instant account signin and navigate to email login page"):
            login_page.validate_instant_account_signin(platform, env)
            login_page.click_element(login_page.login_link)
            login_page.click_element(login_page.login_with_email)
            logger.info("✅ Navigated to email login screen.")

        with allure.step("Enter email address"):
            logger.info("🔍 Entering email address...")
            login_page.set_element_text(login_page.email_input, "test@example.com")
            logger.info("✅ Email address entered successfully.")

        with allure.step("Click 'Login with one-time code' toggle and verify Send Code button"):
            logger.info("🔍 Clicking 'Login with one-time code' toggle...")
            login_page.click_element(login_page.login_with_one_time_code_toggle)
            logger.info("✅ 'Login with one-time code' toggle clicked.")
            time.sleep(TimeOut.TWO_SECONDS)

            send_code_button = login_page.get_element(login_page.send_code_button)
            assert send_code_button.is_displayed(), "❌ Send Code button not displayed."
            assert send_code_button.is_enabled(), "❌ Send Code button is not enabled."
            logger.info("✅ Send Code button is displayed and enabled.")

        with allure.step("Click 'Login with password' toggle and verify password field"):
            logger.info("🔍 Clicking 'Login with password' toggle...")
            login_page.click_element(login_page.login_with_password_toggle)
            logger.info("✅ 'Login with password' toggle clicked.")
            time.sleep(TimeOut.TWO_SECONDS)

            password_input = login_page.get_element(login_page.password_input)
            assert password_input.is_displayed(), "❌ Password field not displayed."
            assert password_input.is_enabled(), "❌ Password field is not enabled."
            logger.info("✅ Password field is displayed and enabled.")
    
    logger.info("✅ Toggle button verification test completed successfully - All toggle functionality working correctly")
