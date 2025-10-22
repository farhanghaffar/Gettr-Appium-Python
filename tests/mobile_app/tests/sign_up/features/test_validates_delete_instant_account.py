import pytest

from tests.mobile_app.pages.account_page import AccountPage
from tests.mobile_app.pages.base_page import BasePage
from tests.mobile_app.pages.profile_page import ProfilePage
from tests.mobile_app.pages.settings import Settings
from tests.mobile_app.pages.side_bar_menu_page import SideBarMenu
from tests.mobile_app.pages.sign_up_page import SignUpPage
from tests.mobile_app.utils.attempts import Attempts
from tests.mobile_app.utils.messages import USERNAME_SIGN_UP
from tests.mobile_app.utils.timers import TimeOut

@pytest.mark.stage_1
@pytest.mark.pre_login
def test_validates_delete_instant_account(app_driver, logger, platform,env):
    # Skip test
    if platform == 'android':
        pytest.skip("Test runs on iOS only")
    driver = app_driver["driver"]
    platform = app_driver["platform"]
    BasePage.init_base(driver, logger, platform)
    sign_up_page = SignUpPage()
    sign_up_page.wait_until_visible_with_retry(sign_up_page.login_link,Attempts.FIVE,TimeOut.THREE_SECONDS)
    sign_up_page.handle_alert_if_present(platform)

    sign_up_page.validate_instant_account_signin(platform,env)
    sign_up_page.is_element_visible(sign_up_page.login_link)

    sign_up_page.click_instant_account(platform)
    sign_up_page.wait_for_content_to_load()
    sign_up_page.wait_until_visible_with_retry(sign_up_page.login_button,Attempts.THREE,TimeOut.THREE_SECONDS)
    username = sign_up_page.get_element_text(sign_up_page.username_value)
    sign_up_page.wait_and_click_element(sign_up_page.view_password)
    password = sign_up_page.get_element_text(sign_up_page.password_value)
    sign_up_page.click_element(sign_up_page.login_button)

    sign_up_page.wait_and_click_element(sign_up_page.reminder_button)
    sign_up_page.wait_for_content_to_load()
    sign_up_page.is_element_visible(sign_up_page.home_button)
    sign_up_page.is_element_visible(sign_up_page.home_create_post_button)

    settings = Settings()
    profile_page = ProfilePage()
    side_bar_menu_page = SideBarMenu()
    side_bar_menu_page.is_element_visible(side_bar_menu_page.profile_icon)
    side_bar_menu_page.click_element(side_bar_menu_page.profile_icon)
    side_bar_menu_page.click_element(side_bar_menu_page.profile_tab)
    username_profile = profile_page.get_profile_text(username, platform)
    assert username in username_profile, USERNAME_SIGN_UP

    # Delete instant account flow
    profile_page.click_element(profile_page.home_button)
    side_bar_menu_page.is_element_visible(side_bar_menu_page.profile_icon)
    side_bar_menu_page.click_element(side_bar_menu_page.profile_icon)
    side_bar_menu_page.click_element(side_bar_menu_page.settings_tab)
    settings.click_element(settings.account_tab)
    account_page = AccountPage()
    account_page.click_element(account_page.delete_account_tab)
    account_page.wait_until_visible_with_retry(account_page.delete_account,Attempts.THREE,TimeOut.THREE_SECONDS)
    account_page.click_element(account_page.delete_account)
    account_page.wait_until_visible_with_retry(sign_up_page.password_input,Attempts.THREE,TimeOut.THREE_SECONDS)
    account_page.set_element_text(sign_up_page.password_input,password)
    account_page.is_element_visible(account_page.delete_confirmation_checkbox)
    account_page.click_element(account_page.delete_confirmation_checkbox)
    account_page.is_element_visible(account_page.delete)


    # ⚠️ Commented out delete action:
    # Clicking this button deletes the Instant Account permanently.
    # If deleted, we can’t sign up or validate sign in flows again with the same account,
    # which blocks subsequent test execution.
    # account_page.click_element(account_page.delete)







