import os
import pytest
from tests.mobile_app.pages.base_page import BasePage
from tests.mobile_app.pages.login_page import LoginPage
from tests.mobile_app.pages.profile_page import ProfilePage
from tests.mobile_app.pages.side_bar_menu_page import SideBarMenu
from tests.mobile_app.pages.sign_up_page import SignUpPage
from tests.mobile_app.utils.attempts import Attempts
from tests.mobile_app.utils.constants import SYED_SHAHBAZ_USERNAME, ACCOUNTS, ALEX_ID_USERNAME
from tests.mobile_app.utils.messages import USERNAME_SIGN_UP
from tests.mobile_app.utils.timers import TimeOut

@pytest.mark.android_only
@pytest.mark.core
@pytest.mark.pre_login
def test_validates_user_can_switch_from_one_account_to_another(app_driver, logger, platform):
    if platform == 'android':
        pytest.skip("Test runs on iOS only")
    driver = app_driver["driver"]
    platform = app_driver["platform"]
    BasePage.init_base(driver, logger, platform)

    sign_up_page = SignUpPage()
    login_page = LoginPage()
    sign_up_page.wait_until_visible_with_retry(sign_up_page.login_link,Attempts.FIVE,TimeOut.THREE_SECONDS)
    sign_up_page.handle_alert_if_present(platform)

    # Signing in with the instant account
    sign_up_page.validate_instant_account_signin(platform)
    sign_up_page.is_element_visible(sign_up_page.login_link)
    sign_up_page.click_instant_account(platform)
    sign_up_page.wait_for_content_to_load()
    sign_up_page.wait_until_visible_with_retry(sign_up_page.login_button,Attempts.THREE,TimeOut.THREE_SECONDS)
    username = sign_up_page.get_element_text(sign_up_page.username_value)
    sign_up_page.click_element(sign_up_page.view_password)
    sign_up_page.get_element_text(sign_up_page.password_value)
    sign_up_page.click_element(sign_up_page.login_button)
    sign_up_page.wait_and_click_element(sign_up_page.reminder_button)
    sign_up_page.wait_for_content_to_load()
    sign_up_page.is_element_visible(sign_up_page.home_button)
    sign_up_page.is_element_visible(sign_up_page.home_create_post_button)

    profile_page = ProfilePage()
    side_bar_menu_page = SideBarMenu()
    side_bar_menu_page.is_element_visible(side_bar_menu_page.profile_icon)
    side_bar_menu_page.click_element(side_bar_menu_page.profile_icon)
    side_bar_menu_page.click_element(side_bar_menu_page.profile_tab)

    # Validate username of instant account after sign-in
    username_profile = profile_page.get_profile_text(username, platform)
    assert username in username_profile, USERNAME_SIGN_UP
    profile_page.click_element(profile_page.home_button)

    # Validate switch accounts options are visible
    side_bar_menu_page.is_element_visible(side_bar_menu_page.profile_icon)
    side_bar_menu_page.click_element(side_bar_menu_page.profile_icon)
    profile_page.is_element_visible(profile_page.switch_profile_icon)
    profile_page.click_element(profile_page.switch_profile_icon)
    accounts_heading = profile_page.get_element_text(profile_page.accounts)
    assert accounts_heading == ACCOUNTS
    profile_page.is_element_visible(profile_page.create_a_new_account)
    profile_page.is_element_visible(profile_page.edit)

    # Switch to Syed Shahbaz account and validate username
    profile_page.click_element(profile_page.add_an_existing_account)
    login_page = LoginPage()
    login_page.click_element(login_page.login_with_email)
    login_page.set_element_text(login_page.email_input,os.getenv("USERNAME"))
    password_input = login_page.get_element(login_page.password_input)
    password_input.click()
    login_page.set_element_text(login_page.password_input, os.getenv("PASSWORD"))
    login_page.click_element(login_page.login_button)
    login_page.wait_and_click_element(login_page.reminder_button)
    login_page.wait_for_content_to_load()
    side_bar_menu_page.click_element(side_bar_menu_page.profile_icon)
    side_bar_menu_page.click_element(side_bar_menu_page.profile_tab)
    username = os.getenv("USERNAME")
    if "alex" in username:
        alex_username = profile_page.get_profile_text(ALEX_ID_USERNAME, platform)
        assert ALEX_ID_USERNAME == alex_username, USERNAME_SIGN_UP
    else:
        syed_shahbaz_username = profile_page.get_profile_text(SYED_SHAHBAZ_USERNAME, platform)
        assert SYED_SHAHBAZ_USERNAME == syed_shahbaz_username, USERNAME_SIGN_UP


    # Switch back to instant account and validate username again
    profile_page.click_element(profile_page.home_button)
    side_bar_menu_page.click_element(side_bar_menu_page.profile_icon)
    profile_page.click_element(profile_page.switch_profile_icon)
    profile_page.click_element(profile_page.switch_account(username_profile))
    login_page.wait_and_click_element(login_page.reminder_button)
    login_page.wait_for_content_to_load()
    side_bar_menu_page.is_element_visible(side_bar_menu_page.profile_icon)
    side_bar_menu_page.click_element(side_bar_menu_page.profile_icon)
    side_bar_menu_page.click_element(side_bar_menu_page.profile_tab)
    username_profile_text = profile_page.get_profile_text(username, platform)
    assert username in username_profile_text, USERNAME_SIGN_UP


    # ✅ Final switch back to Syed Shahbaz and validate username
    profile_page.click_element(profile_page.home_button)
    side_bar_menu_page.click_element(side_bar_menu_page.profile_icon)
    profile_page.click_element(profile_page.switch_profile_icon)
    if "alex" in username:
        profile_page.click_element(profile_page.switch_account(ALEX_ID_USERNAME))
    else:
        profile_page.click_element(profile_page.switch_account(SYED_SHAHBAZ_USERNAME))
    login_page.wait_and_click_element(login_page.reminder_button)
    login_page.wait_for_content_to_load()
    side_bar_menu_page.is_element_visible(side_bar_menu_page.profile_icon)
    side_bar_menu_page.click_element(side_bar_menu_page.profile_icon)
    side_bar_menu_page.click_element(side_bar_menu_page.profile_tab)
    if "alex" in username:
        username_text = profile_page.get_profile_text(ALEX_ID_USERNAME, platform)
        assert ALEX_ID_USERNAME == username_text, USERNAME_SIGN_UP
    else:
        username_text = profile_page.get_profile_text(SYED_SHAHBAZ_USERNAME, platform)
        assert SYED_SHAHBAZ_USERNAME == username_text, USERNAME_SIGN_UP







