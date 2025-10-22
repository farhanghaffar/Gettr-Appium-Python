import pytest
from tests.mobile_app.pages.account_page import AccountPage
from tests.mobile_app.pages.base_page import BasePage
from tests.mobile_app.pages.profile_page import ProfilePage
from tests.mobile_app.pages.settings import Settings
from tests.mobile_app.pages.side_bar_menu_page import SideBarMenu
from tests.mobile_app.pages.sign_up_page import SignUpPage
from tests.mobile_app.utils.attempts import Attempts
from tests.mobile_app.utils.constants import LOGGED_OUT_MESSAGE
from tests.mobile_app.utils.messages import USERNAME_SIGN_UP, LOG_OUT
from tests.mobile_app.utils.timers import TimeOut

@pytest.mark.stage_1
@pytest.mark.pre_login
def test_validates_home_page_landing_and_instant_account_creation_and_log_out_instant_account(app_driver, logger, platform,env):
    driver = app_driver["driver"]
    platform = app_driver["platform"]
    # Skip test
    if platform == 'android':
        pytest.skip("Test runs on iOS only")
    BasePage.init_base(driver, logger, platform)
    sign_up_page = SignUpPage()
    sign_up_page.wait_until_visible_with_retry(sign_up_page.login_link,Attempts.FIVE,TimeOut.THREE_SECONDS)
    sign_up_page.handle_alert_if_present(platform)

    # Validate home page landing
    sign_up_page.is_instant_account_visible(env)
    sign_up_page.validate_instant_account_signin(platform,env)
    sign_up_page.is_element_visible(sign_up_page.login_link)

    # Validate instant account creation and username
    sign_up_page.click_instant_account(platform)
    sign_up_page.wait_for_content_to_load()
    sign_up_page.wait_until_visible_with_retry(sign_up_page.start_exploring,Attempts.FIFTEEN,TimeOut.THREE_SECONDS)
    username = sign_up_page.get_element_text(sign_up_page.username_value)
    sign_up_page.click_element(sign_up_page.login_button)
    sign_up_page.wait_and_click_element(sign_up_page.reminder_button)
    sign_up_page.wait_for_content_to_load()
    sign_up_page.is_element_visible(sign_up_page.home_button)
    sign_up_page.is_element_visible(sign_up_page.live_section)
    sign_up_page.is_element_visible(sign_up_page.home_create_post_button)

    settings = Settings()
    profile_page = ProfilePage()
    side_bar_menu_page = SideBarMenu()
    side_bar_menu_page.is_element_visible(side_bar_menu_page.profile_icon)
    side_bar_menu_page.click_element(side_bar_menu_page.profile_icon)
    side_bar_menu_page.click_element(side_bar_menu_page.profile_tab)
    username_profile = profile_page.get_profile_text(username, platform)
    assert username in username_profile, USERNAME_SIGN_UP

    # Validate log out flow
    profile_page.click_element(profile_page.home_button)
    side_bar_menu_page.is_element_visible(side_bar_menu_page.profile_icon)
    side_bar_menu_page.click_element(side_bar_menu_page.profile_icon)
    side_bar_menu_page.click_element(side_bar_menu_page.settings_tab)
    settings.click_element(settings.account_tab)


    account_page = AccountPage()
    account_page.click_element(account_page.account_information)
    account_page.is_element_visible(account_page.log_out)
    account_page.click_element(account_page.log_out)
    account_page.click_element(account_page.do_not_save_and_log_out)

    # Validate log out confirmation message
    logged_out_message = account_page.validate_log_out_message(platform, account_page.log_out_pop_up)
    assert logged_out_message == LOGGED_OUT_MESSAGE, LOG_OUT

    # Validate user is redirected back to sign up screen

    # side_bar_menu_page.is_element_visible(side_bar_menu_page.profile_icon)
    # side_bar_menu_page.click_element(side_bar_menu_page.profile_icon)
    # side_bar_menu_page.click_element(side_bar_menu_page.profile_tab)
    # side_bar_menu_page.wait_for_content_to_load(TimeOut.TWO_SECONDS)
    # sign_up_page.is_instant_account_visible(env)







