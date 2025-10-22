import pytest
import allure
from tests.mobile_app.pages.login_page import LoginPage
from tests.mobile_app.pages.home_page import HomePage
from tests.mobile_app.pages.base_page import BasePage

@allure.epic("Smoke Tests")
@allure.feature("Login Module - Feature Tests")
@allure.story("Login and Logout Flow")
@pytest.mark.core
@pytest.mark.post_login
@pytest.mark.stage_1
def test_login_successful_and_logout_flow(app_driver, logger, platform, env):

    driver = app_driver["driver"]
    platform = app_driver["platform"]
    BasePage.init_base(driver, logger, platform)

    login_page = LoginPage()
    home_page = HomePage()
    with allure.step("🚀 Starting login successful test"):
        logger.info("🚀 Starting login successful test...")

    with allure.step("🔑 Logging in user"):
        logger.info("🔑 Attempting to log in user...")
        login_page.login_user()
        logger.info("✅ User login successful")

    with allure.step("🔍 Validating home page elements"):
        logger.info("🔍 Validating home page elements...")
        home_page.validate_home_page_elements()
        logger.info("✅ All home page elements validated successfully")

    with allure.step("🚪 Performing logout workflow"):
        logger.info("🚪 Initiating logout workflow...")
        login_page.perform_logout_workflow(platform,env)
        logger.info("✅ Logout workflow completed successfully")

    with allure.step("🎯 Final verification"):
        logger.info("🎯 Login + Logout test completed successfully")

