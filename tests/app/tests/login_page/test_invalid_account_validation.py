import pytest
import allure
from tests.app.factories.page_factory import get_login_page
from tests.app.utils.test_helpers import page_source_logger


@allure.epic("Smoke Tests")
@allure.feature("Login Module")
@allure.story("Invalid Account Validation")
@pytest.mark.smoke
@pytest.mark.pre_login
@page_source_logger()
def test_invalid_account_validation(app_driver, logger, platform, env):
    """
    Test Case: LP_08 - Verify invalid account/email validation

    Test Steps:
    1. Launch the App
    2. Load Login Page
    3. Navigate to login with credentials
    4. Login with invalid/non-existent email and valid password
    5. Verify error message appears for invalid account
    """

    driver = app_driver["driver"]
    platform = app_driver["platform"]

    login_page = get_login_page(platform=platform, driver=driver, logger=logger)
    login_page.load_login_page(env=env)
    login_page.navigate_to_login_with_credentials()

    invalid_email = "nonexistent@invalid.com"
    valid_password = "ValidPassword123"
    logger.info("Entering invalid email and valid password...")
    login_page.login_with_credentials(invalid_email, valid_password)

    login_page.is_element_visible(login_page.invalid_account_error_message)
    error_text = login_page.get_element_text_cross_platform(
        login_page.invalid_account_error_message, platform
    )
    logger.info(f"Found error message: {error_text}")
    assert "Sorry, there was no account with that information" in error_text, (
        f"Expected invalid account error message not found. Got: {error_text}"
    )
