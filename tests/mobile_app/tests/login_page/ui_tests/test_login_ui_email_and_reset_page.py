import allure
import pytest

from tests.mobile_app.pages.base_page import BasePage
from tests.mobile_app.pages.login_page import LoginPage
from tests.mobile_app.utils.constants import (
    LOG_IN_TEXT,
    EMAIL_ADDRESS_OR_USERNAME_TEXT,
    FORGET_PASSWORD_TEXT,
    PASSWORD,
    RESET_PASSWORD,
    PLEASE_ENTER_YOUR_EMAIL_ADDRESS,
    WE_WILL_SEND_YOU_A_VERIFICATION_CODE,
    EMAIL_ADDRESS,
    LOG_IN_WITH_ONE_TIME,
)

from tests.mobile_app.utils.constants import SIGN_UP, DO_NOT_HAVE_ACCOUNT


@allure.epic("Smoke Tests")
@allure.feature("Login Module - UI Tests")
@allure.story("Login Page Ui Validations")
@pytest.mark.smoke
@pytest.mark.pre_login
@pytest.mark.stage_1
def test_validate_ui_of_login_email_or_username_page(app_driver, logger, platform, env):
    if platform == "android":
        pytest.skip("Skipping test for Android platform")
    driver = app_driver["driver"]
    platform = app_driver["platform"]
    BasePage.init_base(driver, logger, platform)

    logger.info("🚀 Starting login page load verification test...")
    login_page = LoginPage()
    login_page.wait_until_visible_with_retry(login_page.login_link)
    login_page.handle_alert_if_present(platform)
    login_page.validate_instant_account_signin(platform, env)

    # Step 2: Navigate to login page with credentials
    login_page.click_element(login_page.login_link)

    # Step 3: Navigate to the Email / Username tab
    login_page.click_element(login_page.login_with_email)

    with allure.step("Verifying 'Back' button is present"):
        login_go_back = login_page.get_element(login_page.login_go_back)
        assert login_go_back.is_displayed(), "❌ 'Back' button is not displayed"
        logger.info("✅ 'Back' button is displayed")

    with allure.step("Verifying 'Log In' text is present"):
        login_heading = login_page.get_element(login_page.login_heading)
        assert login_heading.is_displayed(), "❌ 'Log In' text is not displayed"
        logger.info(f"🔍 Found login heading text: '{login_heading.text}'")
        if platform == "ios":
            assert (
                login_heading.text == LOG_IN_TEXT
            ), f"❌ 'Log In' text is not validated. Got: '{login_heading.text}'"
        else:
            content_desc = login_heading.get_attribute("content-desc")
            assert (
                content_desc == "Log In"
            ), f"❌ 'Log In' text is not validated. Expected: 'Log In', Got: '{content_desc}'"
        logger.info("✅ 'Log In' text is displayed")

    with allure.step("Verifying 'Phone' button is present"):
        login_phone = login_page.get_element(login_page.login_phone)
        assert login_phone.is_displayed(), "❌ 'Phone' button is not displayed"
        logger.info("✅ 'Phone' button is displayed")

    with allure.step("Verifying 'Email / Username' button is present"):
        login_email_or_username = login_page.get_element(
            login_page.login_email_or_username
        )
        assert (
            login_email_or_username.is_displayed()
        ), "❌ 'Email / Username' button is not displayed"
        logger.info("✅ 'Email / Username' button is displayed")

    with allure.step("Verifying 'Email address or username' input field is present"):
        email_address_or_username_input = login_page.get_element(
            login_page.email_address_or_username_input
        )
        assert (
            email_address_or_username_input.is_displayed()
        ), "❌ 'Email address or username' input field is not displayed"
        if platform == "ios":
            assert (
                email_address_or_username_input.text == EMAIL_ADDRESS_OR_USERNAME_TEXT
            ), "❌ 'Email address or username' input field is not validated"
        else:
            content_desc = email_address_or_username_input.get_attribute("hint")
            assert (
                content_desc == "Email address or username"
            ), f"❌ 'Email address or username' input field is not validated. Expected: 'Email address or username', Got: '{content_desc}'"
        logger.info("✅ 'Email address or username' input field is displayed")

    with allure.step("Verifying 'Password' input field is present"):
        password_input_field = login_page.get_element(login_page.password_input_field)
        assert (
            password_input_field.is_displayed()
        ), "❌ 'Password' input field is not displayed"
        if platform == "ios":
            assert (
                password_input_field.text == PASSWORD
            ), "❌ 'Password' input field is not validated"
        else:
            content_desc = password_input_field.get_attribute("hint")
            assert (
                content_desc == "Password"
            ), f"❌ 'Password' input field is not validated. Expected: 'Password', Got: '{content_desc}'"
        logger.info("✅ 'Password' input field is displayed")

    with allure.step("Verifying 'Show password icon' button is present"):
        show_password_icon = login_page.get_element(login_page.show_password_icon)
        assert (
            show_password_icon.is_displayed()
        ), "❌ 'Show password icon' button is not displayed"
        logger.info("✅ 'Show password icon' button is displayed")

    with allure.step("Verifying 'Forgot password' link is present"):
        forgot_password_button = login_page.get_element(
            login_page.forgot_password_button
        )
        assert (
            forgot_password_button.is_displayed()
        ), "❌ 'Forgot password' link is not displayed"
        if platform == "ios":
            assert (
                forgot_password_button.text == FORGET_PASSWORD_TEXT
            ), "❌ 'Forgot password' link is not validated"
        else:
            content_desc = forgot_password_button.get_attribute("content-desc")
            assert (
                content_desc == "Forgot password"
            ), f"❌ 'Forgot password' link is not validated. Expected: 'Forgot password', Got: '{content_desc}'"
        logger.info("✅ 'Forgot password' link is displayed")

    with allure.step("Verifying 'Log In' button is present"):
        login_button_on_email_or_username_tab = login_page.get_element(
            login_page.login_button_on_email_or_username_tab
        )
        assert (
            login_button_on_email_or_username_tab.is_displayed()
        ), "❌ 'Log In' button is not displayed"
        if platform == "ios":
            assert (
                login_button_on_email_or_username_tab.text == LOG_IN_TEXT
            ), "❌ 'Log In' button is not validated"
        else:
            content_desc = login_button_on_email_or_username_tab.get_attribute(
                "content-desc"
            )
            assert (
                content_desc == "Log In"
            ), f"❌ 'Log In' button is not validated. Expected: 'Log In', Got: '{content_desc}'"
        logger.info("✅ 'Log In' button is displayed")

    with allure.step("Verifying 'Log in with one-time code' link is present"):
        log_in_with_one_time_code = login_page.get_element(
            login_page.log_in_with_one_time_code
        )
        assert (
            log_in_with_one_time_code.is_displayed()
        ), "❌ 'Log in with one-time code' link is not displayed"
        if platform == "ios":
            assert (
                log_in_with_one_time_code.text == LOG_IN_WITH_ONE_TIME
            ), "❌ 'Log in with one-time code' link is not validated"
        else:
            content_desc = log_in_with_one_time_code.get_attribute("content-desc")
            assert (
                content_desc == "Log in with one-time code"
            ), f"❌ 'Log in with one-time code' link is not validated. Expected: 'Log in with one-time code', Got: '{content_desc}'"
        logger.info("✅ 'Log in with one-time code' link is displayed")

    with allure.step("Verifying 'Sign up' link is present"):
        sign_up_button_on_email_or_username_tab = login_page.get_element(
            login_page.sign_up_button_on_email_or_username_tab
        )
        assert (
            sign_up_button_on_email_or_username_tab.is_displayed()
        ), "❌ 'Sign up' link is not displayed"
        if platform == "ios":
            assert (
                sign_up_button_on_email_or_username_tab.text == SIGN_UP
            ), "❌ 'Sign up' link is not validated"
        else:
            content_desc = sign_up_button_on_email_or_username_tab.get_attribute(
                "content-desc"
            )
            assert (
                content_desc == "Sign up"
            ), f"❌ 'Sign up' link is not validated. Expected: 'Sign up', Got: '{content_desc}'"
        logger.info("✅ 'Sign up' link is displayed")

    with allure.step("Verifying 'Don't have an account?' link is present"):
        do_not_have_account_label = login_page.get_element(
            login_page.do_not_have_account_label
        )
        assert (
            do_not_have_account_label.is_displayed()
        ), "❌ 'Don't have an account?' link is not displayed"
        if platform == "ios":
            assert (
                DO_NOT_HAVE_ACCOUNT in do_not_have_account_label.text
            ), "❌ 'Don't have an account?' text is not displayed"
       
        logger.info("✅ 'Don't have an account?' link is displayed")

    # Step 4: Navigate to the Log in with one-time code
    login_page.click_element(login_page.log_in_with_one_time_code)

    with allure.step("Verifying 'Back' button is present"):
        login_go_back = login_page.get_element(login_page.login_go_back)
        assert login_go_back.is_displayed(), "❌ 'Back' button is not displayed"
        logger.info("✅ 'Back' button is displayed")

    with allure.step("Verifying 'Log In' text is present"):
        login_heading = login_page.get_element(login_page.login_heading)
        assert login_heading.is_displayed(), "❌ 'Log In' text is not displayed"
        if platform == "ios":
            assert (
                login_heading.text == LOG_IN_TEXT
            ), "❌ 'Log In' text is not validated"
        else:
            content_desc = login_heading.get_attribute("content-desc")
            assert (
                content_desc == "Log In"
            ), f"❌ 'Log In' text is not validated. Expected: 'Log In', Got: '{content_desc}'"
        logger.info("✅ 'Log In' text is displayed")

    with allure.step("Verifying 'Phone' button is present"):
        login_phone = login_page.get_element(login_page.login_phone)
        assert login_phone.is_displayed(), "❌ 'Phone' button is not displayed"
        logger.info("✅ 'Phone' button is displayed")

    with allure.step("Verifying 'Email' button is present"):
        login_email_or_username = login_page.get_element(login_page.login_email_button)
        assert (
            login_email_or_username.is_displayed()
        ), "❌ 'Email' button is not displayed"
        logger.info("✅ 'Email' button is displayed")

    with allure.step("Verifying 'Email address' input field is present"):
        email_address_or_username_input = login_page.get_element(
            login_page.email_address_input
        )
        assert (
            email_address_or_username_input.is_displayed()
        ), "❌ 'Email address' input field is not displayed"
        if platform == "ios":
            assert (
                email_address_or_username_input.text == EMAIL_ADDRESS
            ), "❌ 'Email address' input field is not validated"
        logger.info("✅ 'Email address' input field is displayed")

    with allure.step("Verifying 'Send Code' button is present"):
        send_code_button = login_page.get_element(login_page.send_code_button)
        assert send_code_button.is_displayed(), "❌ 'Send Code' button is not displayed"
        logger.info("✅ 'Send Code' button is displayed")

    with allure.step("Verifying 'Login with password' toggle is present"):
        login_with_password_toggle = login_page.get_element(
            login_page.log_in_with_password_link
        )
        assert (
            login_with_password_toggle.is_displayed()
        ), "❌ 'Login with password' toggle is not displayed"
        logger.info("✅ 'Login with password' toggle is present")

    with allure.step("Verifying 'Sign up' link is present"):
        sign_up_button_on_email_or_username_tab = login_page.get_element(
            login_page.sign_up_button_on_email_or_username_tab
        )
        assert (
            sign_up_button_on_email_or_username_tab.is_displayed()
        ), "❌ 'Sign up' link is not displayed"
        if platform == "ios":
            assert (
                sign_up_button_on_email_or_username_tab.text == SIGN_UP
            ), "❌ 'Sign up' link is not validated"
        else:
            content_desc = sign_up_button_on_email_or_username_tab.get_attribute(
                "content-desc"
            )
            assert (
                content_desc == "Sign up"
            ), f"❌ 'Sign up' link is not validated. Expected: 'Sign up', Got: '{content_desc}'"
        logger.info("✅ 'Sign up' link is displayed")

    with allure.step("Verifying 'Don't have an account?' link is present"):
        do_not_have_account_label = login_page.get_element(
            login_page.do_not_have_account_label
        )
        assert (
            do_not_have_account_label.is_displayed()
        ), "❌ 'Don't have an account?' link is not displayed"
        if platform == "ios":
            assert (
                DO_NOT_HAVE_ACCOUNT in do_not_have_account_label.text
            ), "❌ 'Don't have an account?' text is not displayed"
        else:
            content_desc = do_not_have_account_label.get_attribute("content-desc")
            assert (
                content_desc == "Don't have an account?"
            ), f"❌ 'Don't have an account?' text is not displayed. Expected: 'Don't have an account?', Got: '{content_desc}'"
        logger.info("✅ 'Don't have an account?' link is displayed")

    logger.info(
        "✅ Login page load verification test completed successfully - All elements are present and functional"
    )


@allure.epic("Smoke Tests")
@allure.feature("Login Module - UI Tests")
@allure.story("Login Resest Password Page Ui Validations")
@pytest.mark.smoke
@pytest.mark.pre_login
@pytest.mark.stage_1
def test_validate_ui_of_login_reset_page(app_driver, logger, platform, env):
    if platform == "android":
        pytest.skip("Skipping test for Android platform")
    driver = app_driver["driver"]
    platform = app_driver["platform"]
    BasePage.init_base(driver, logger, platform)

    logger.info("🚀 Starting login page load verification test...")
    login_page = LoginPage()
    login_page.wait_until_visible_with_retry(login_page.login_link)
    login_page.handle_alert_if_present(platform)
    login_page.validate_instant_account_signin(platform, env)
    login_page.click_element(login_page.login_link)

    # Step 3: Navigate to the Email / Username tab
    login_page.click_element(login_page.login_with_email)

    # Step 3: Navigate to the Email / Username tab
    login_page.click_element(login_page.forgot_password_button)
    # login_page.wait_until_visible_with_retry(login_page.login_link)

    with allure.step("Verifying 'Back' button is present"):
        login_go_back = login_page.get_element(login_page.reset_go_back)
        assert login_go_back.is_displayed(), "❌ 'Back' button is not displayed"
        logger.info("✅ 'Back' button is displayed")

    with allure.step("Verifying 'Reset Password' text is present"):
        reset_password = login_page.get_element(login_page.reset_password)
        assert (
            reset_password.is_displayed()
        ), "❌ 'Reset Password' text is not displayed"
        if platform == "ios":
            assert (
                reset_password.text == RESET_PASSWORD
            ), "❌ 'Reset Password' text is not validated"
        else:
            content_desc = reset_password.get_attribute("content-desc")
            assert (
                content_desc == "Reset Password"
            ), f"❌ 'Reset Password' text is not validated. Expected: 'Reset Password', Got: '{content_desc}'"
        logger.info("✅ 'Reset Password' text is displayed")

    with allure.step("Verifying 'Phone' button is present"):
        login_phone = login_page.get_element(login_page.login_phone)
        assert login_phone.is_displayed(), "❌ 'Phone' button is not displayed"
        logger.info("✅ 'Phone' button is displayed")

    with allure.step("Verifying 'Email' button is present"):
        login_email_or_username = login_page.get_element(login_page.login_email_button)
        assert (
            login_email_or_username.is_displayed()
        ), "❌ 'Email' button is not displayed"
        logger.info("✅ 'Email' button is displayed")

    with allure.step("Verifying 'Please enter your email address.' text is present"):
        please_enter_your_email_address = login_page.get_element(
            login_page.please_enter_your_email_address
        )
        assert (
            please_enter_your_email_address.is_displayed()
        ), "❌ 'Please enter your email address.' text is not displayed"
        if platform == "ios":
            assert (
                please_enter_your_email_address.text == PLEASE_ENTER_YOUR_EMAIL_ADDRESS
            ), "❌ 'Please enter your email address.' text is not validated"
        else:
            content_desc = please_enter_your_email_address.get_attribute("content-desc")
            assert (
                content_desc == "Please enter your email address."
            ), f"❌ 'Please enter your email address.' text is not validated. Expected: 'Please enter your email address.', Got: '{content_desc}'"
        logger.info("✅ 'Email' button is displayed")

    with allure.step("Verifying 'Please enter your email address.' text is present"):
        we_will_send_you_a_verification_codes = login_page.get_element(
            login_page.we_will_send_you_a_verification_codes
        )
        assert (
            we_will_send_you_a_verification_codes.is_displayed()
        ), "❌ 'Please enter your email address.' text is not displayed"
        if platform == "ios":
            assert (
                we_will_send_you_a_verification_codes.text
                == WE_WILL_SEND_YOU_A_VERIFICATION_CODE
            ), "❌ 'Please enter your email address.' text is not validated"
        else:
            content_desc = we_will_send_you_a_verification_codes.get_attribute(
                "content-desc"
            )
            assert (
                content_desc == "We will send you a verification code."
            ), f"❌ 'Please enter your email address.' text is not validated. Expected: 'We will send you a verification code.', Got: '{content_desc}'"
        logger.info("✅ 'Email' button is displayed")

    with allure.step("Verifying 'Email address' input field is present"):
        email_address_or_username_input = login_page.get_element(
            login_page.email_address_input
        )
        assert (
            email_address_or_username_input.is_displayed()
        ), "❌ 'Email address' input field is not displayed"
        if platform == "ios":
            assert (
                email_address_or_username_input.text == EMAIL_ADDRESS
            ), "❌ 'Email address' input field is not validated"
        else:
            content_desc = email_address_or_username_input.get_attribute("content-desc")
            assert (
                content_desc == "Email address"
            ), f"❌ 'Email address' input field is not validated. Expected: 'Email address', Got: '{content_desc}'"
        logger.info("✅ 'Email address' input field is displayed")

    with allure.step("Verifying 'Send Code' button is present"):
        send_code_button = login_page.get_element(login_page.send_code_button)
        assert send_code_button.is_displayed(), "❌ 'Send Code' button is not displayed"
        logger.info("✅ 'Send Code' button is displayed")

    logger.info(
        "✅ Login page load verification test completed successfully - All elements are present and functional"
    )
