import pytest
import allure
from tests.mobile_app.pages.base_page import BasePage
from tests.mobile_app.pages.login_page import LoginPage
from tests.mobile_app.utils.constants import LOG_IN_WITH_YOUR_SOCIAL_MEDIA , LOG_IN_WITH_PHONE_OR_EMAIL, PHONE, EMAIL_OR_USERNAME, LOGIN_ISSUE_SUPPORT, \
    HELP_CENTER_BUTTON_TEXT, CANCEL_TEXT

@allure.epic("Smoke Tests")
@allure.feature("Login Module - UI Tests")
@allure.story("Login Phone Page Ui Validations")
@pytest.mark.smoke
@pytest.mark.pre_login
@pytest.mark.stage_1
def test_validate_ui_of_login_with_phone_page(app_driver, logger, platform, env):
    if platform == "android":
        pytest.skip("Skipping test for Android platform")
    driver = app_driver["driver"]
    platform = app_driver["platform"]
    BasePage.init_base(driver, logger, platform)

    logger.info("🚀 Starting login page load verification test...")
    login_page = LoginPage()
    login_page.wait_until_visible_with_retry(login_page.login_link)

    # Handle iOS alert if needed
    login_page.handle_alert_if_present(platform)

    # Step 1: Initialize login page and validate instant account signin
    login_page.validate_instant_account_signin(platform, env)

    # Step 2: Navigate to login page with credentials
    login_page.click_element(login_page.login_link)

    with allure.step("Verifying 'Back' button is present"):
        go_back = login_page.get_element(login_page.go_back)
        assert go_back.is_displayed(), "❌ Back button is not displayed"
        logger.info("✅ Back button is displayed")

    with allure.step("Verifying 'Info support question mark' button is present"):
        info_support_question_mark = login_page.get_element(login_page.info_support_question_mark)
        assert info_support_question_mark.is_displayed(), "❌ 'Info support question mark' button is not displayed"
        logger.info("✅ 'Info support question mark' button is displayed")

    with allure.step("Verifying 'GETTR' logo is present"):
        gettr_logo = login_page.get_element(login_page.gettr_logo)
        assert gettr_logo.is_displayed(), "❌ 'GETTR' logo is not displayed"
        logger.info("✅ 'GETTR' logo is displayed")

    with allure.step("Verifying 'Log in with your social media' is present"):
        login_with_your_social_media = login_page.get_element(login_page.login_with_your_social_media)
        assert login_with_your_social_media.text == LOG_IN_WITH_YOUR_SOCIAL_MEDIA, "❌ 'Log in with your social media' text is not validated"
        logger.info("✅ Log in with your social media text is displayed")

    with allure.step("Verifying 'Google' logo is present"):
        google_link = login_page.get_element(login_page.google_link)
        assert google_link.is_displayed(), "❌ Google logo is not displayed"
        logger.info("✅ Google logo is displayed")

    with allure.step("Verifying 'Apple' logo is present"):
        apple_link = login_page.get_element(login_page.apple_link)
        assert apple_link.is_displayed(), "❌ Apple logo is not displayed"
        logger.info("✅ Apple logo is displayed")

    with allure.step("Verifying 'More' logo is present"):
        more_link = login_page.get_element(login_page.more_link)
        assert more_link.is_displayed(), "❌ More logo is not displayed"
        logger.info("✅ More logo is displayed")

    with allure.step("Verifying 'Or Partition' text is present"):
        or_partition = login_page.get_element(login_page.or_partition)
        assert or_partition.is_displayed(), "❌ Or Partition text is not displayed"
        logger.info("✅ Or Partition text is displayed")

    with allure.step("Verifying 'Log in with Phone Or Email' text is present"):
        log_in_with_phone_or_email = login_page.get_element(login_page.log_in_with_phone_or_email)
        assert log_in_with_phone_or_email.text == LOG_IN_WITH_PHONE_OR_EMAIL, "❌ 'Log in with Phone Or Email' text is not validated"
        logger.info("✅ Log in with Phone Or Email text is displayed")

    with allure.step("Verifying 'Phone' button is present"):
        phone = login_page.get_element(login_page.phone)
        assert phone.is_displayed(), "❌ Phone button is not displayed"
        assert phone.text == PHONE, "❌ 'Phone' button is not validated"
        logger.info("✅ 'Phone' button is displayed")

    with allure.step("Verifying 'Email / Username' button is present"):
        email_or_username = login_page.get_element(login_page.email_or_username)
        assert email_or_username.is_displayed(), "❌ 'Email / Username' button is not displayed"
        assert email_or_username.text == EMAIL_OR_USERNAME, "❌ 'Email / Username' button is not validated"
        logger.info("✅ 'Email / Username' button is displayed")

    with allure.step("Verifying 'Country code' dropdown is present"):
        number_dropdown = login_page.get_element(login_page.number_dropdown)
        assert number_dropdown.is_displayed(), "❌ 'Country code' dropdown is not displayed"
        logger.info("✅ 'Country code' dropdown is displayed")

    with allure.step("Verifying 'Phone number' input is present"):
        phone_number_input = login_page.get_element(login_page.phone_number_input)
        assert phone_number_input.is_displayed(), "❌ 'Phone number' input is not displayed"
        logger.info("✅ 'Phone number' input is displayed")

    with allure.step("Verifying 'Send Code' button is present"):
        send_code_button = login_page.get_element(login_page.send_code_button)
        assert send_code_button.is_displayed(), "❌ 'Send Code' button is not displayed"
        logger.info("✅ 'Send Code' button is displayed")

    with allure.step("Verifying 'Sign up for GETTR' link is present"):
        sign_up_for_gettr = login_page.get_element(login_page.sign_up_for_gettr)
        assert sign_up_for_gettr.is_displayed(), "❌ 'Sign up for GETTR' link is not displayed"
        logger.info("✅ 'Sign up for GETTR' link is displayed")

    logger.info("✅ Login page load verification test completed successfully - All elements are present and functional")

@allure.epic("Smoke Tests")
@allure.feature("Login Module - UI Tests")
@allure.story("Login Trouble logging Page Ui Validations")
@pytest.mark.smoke
@pytest.mark.pre_login
@pytest.mark.stage_1
def test_validate_ui_of_login_having_trouble_logging_in_popup(app_driver, logger, platform, env):
    if platform == "android":
        pytest.skip("Skipping test for Android platform")
    driver = app_driver["driver"]
    platform = app_driver["platform"]
    BasePage.init_base(driver, logger, platform)
    logger.info("🚀 Starting login page load verification test...")
    login_page = LoginPage()
    login_page.wait_until_visible_with_retry(login_page.login_link)
    login_page.handle_alert_if_present(platform)

    # Step 1: Initialize login page and validate instant account signin
    login_page.validate_instant_account_signin(platform, env)

    # Step 2: Navigate to login page with credentials
    login_page.click_element(login_page.login_link)

    # Step 3: Navigate to login page with credentials
    login_page.click_element(login_page.info_support_question_mark)
    login_page.wait_until_visible_with_retry(login_page.having_trouble_logging_in)

    with allure.step("Verifying 'Having trouble logging in?' text is present"):
        having_trouble_logging_in = login_page.get_element(login_page.having_trouble_logging_in)
        assert having_trouble_logging_in.is_displayed(), "❌ 'Having trouble logging in?' text is not displayed"
        logger.info("✅ 'Having trouble logging in?' text is displayed")

    with allure.step("Verifying 'Login issue support' text is present"):
        login_issue_support_text = login_page.get_element(login_page.login_issue_support_text)
        assert login_issue_support_text.is_displayed(), "❌ 'Login issue support' text is not displayed"
        assert login_issue_support_text.text == LOGIN_ISSUE_SUPPORT, "❌ 'Login issue support' text is not validated"
        logger.info("✅ 'Login issue support' text is displayed")

    with allure.step("Verifying 'Help Center' button is present"):
        help_centre_button = login_page.get_element(login_page.help_centre_button)
        assert help_centre_button.is_displayed(), "❌ 'Help Center' button is not displayed"
        assert help_centre_button.text == HELP_CENTER_BUTTON_TEXT, "❌ 'Help Center' button is not validated"
        assert help_centre_button.is_displayed(), "❌ 'Help Center' button is not displayed"
        logger.info("✅ 'Help Center' button is displayed")

    with allure.step("Verifying 'Cancel' button is present"):
        cancel_button = login_page.get_element(login_page.cancel_button)
        assert cancel_button.is_displayed(), "❌ 'Cancel' button is not displayed"
        assert cancel_button.text == CANCEL_TEXT, "❌ 'Cancel' button is not validated"
        logger.info("✅ 'Cancel' button is displayed")

    logger.info("✅ Login page load verification test completed successfully - All elements are present and functional")
