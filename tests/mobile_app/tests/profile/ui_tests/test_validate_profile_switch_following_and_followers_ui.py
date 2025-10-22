import pytest
from tests.mobile_app.pages.base_page import BasePage
from tests.mobile_app.pages.home_page import HomePage
from tests.mobile_app.pages.profile_page import ProfilePage
from tests.mobile_app.pages.side_bar_menu_page import SideBarMenu
from tests.mobile_app.utils.constants import ACCOUNTS, NEW_ACCOUNT_OPTION, EXISTING_ACCOUNT_OPTION

@pytest.mark.core
@pytest.mark.pre_login
@pytest.mark.switch_account_ui
@pytest.mark.stage_1
@pytest.mark.requires_login
def test_validate_switch_account_ui_options(app_driver, logger, platform):
    driver = app_driver["driver"]
    platform = app_driver["platform"]
    logger = app_driver["logger"]
    BasePage.init_base(driver, logger, platform)

    home_page = HomePage()
    profile_button = home_page.get_element(home_page.avatar_button)
    assert profile_button.is_displayed(), "❌ Profile Icon is not visible"
    home_page.click_element(home_page.avatar_button)

    profile_page = ProfilePage()
    side_bar = SideBarMenu()

    username_text = side_bar.get_username_text()
    logger.info(f"{username_text}")
    user_name = username_text.split("@")[1]
    logger.info(f"{user_name}")

    side_bar.validate_profile_image(user_name)
    logger.info("Profile image validated successfully")

    username = side_bar.get_element(side_bar.username(user_name))
    assert username.is_displayed(), "❌ Username is not visible"

    following = side_bar.get_element(side_bar.following_button)
    assert following.is_displayed(), "❌ Following option is not visible"

    followers = side_bar.get_element(side_bar.followers_button)
    assert followers.is_displayed(), "❌ Followers option is not visible"

    switch_account = side_bar.get_switch_account_button(user_name)
    assert switch_account.is_displayed(), "❌ Switch account button is not visible"
    switch_account.click()

    if platform == "ios":
        accounts_heading = profile_page.get_element_text(profile_page.accounts)
        assert accounts_heading == ACCOUNTS, "❌ Accounts heading is not visible"

    edit_button = profile_page.get_element(profile_page.edit)
    assert edit_button.is_displayed(), "❌ Edit button is not visible"

    selected_account = profile_page.get_element(profile_page.selected_account(user_name))
    assert selected_account.is_displayed(), "❌ Selected account is not visible"

    new_account_option = profile_page.get_element_text_cross_platform(profile_page.create_a_new_account, platform)
    assert new_account_option == NEW_ACCOUNT_OPTION, "❌ Add new account option is not visible"

    existing_account_option = profile_page.get_element_text_cross_platform(profile_page.add_an_existing_account, platform)
    assert existing_account_option == EXISTING_ACCOUNT_OPTION, "❌ Add existing account option is not visible"