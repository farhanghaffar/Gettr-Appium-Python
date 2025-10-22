import pytest

from tests.mobile_app.pages.base_page import BasePage
from tests.mobile_app.pages.login_page import LoginPage
from tests.mobile_app.pages.profile_page import ProfilePage
from tests.mobile_app.pages.side_bar_menu_page import SideBarMenu
from tests.mobile_app.utils.attempts import Attempts
from tests.mobile_app.utils.constants import PROFILE , MESSAGES , SETTINGS  , ABOUT  , DOWNLOADS , ANALYTICS , BOOKMARKS
from tests.mobile_app.utils.timers import TimeOut


@pytest.mark.post_login
@pytest.mark.stage_1
@pytest.mark.ui
@pytest.mark.stage_2
@pytest.mark.requires_login
def test_validates_sidebar_menu_list_and_profile_page_loads(app_driver, logger, platform):
    
    driver = app_driver["driver"]
    platform = app_driver["platform"]
    BasePage.init_base(driver, logger, platform)
    login_page = LoginPage()

    # Validate sidebar menu elements
    side_bar_menu_page = SideBarMenu()
    side_bar_menu_page.wait_until_visible_with_retry(side_bar_menu_page.home_button, Attempts.THREE,TimeOut.THREE_SECONDS)
    side_bar_menu_page.wait_and_click_element(side_bar_menu_page.home_button)
    side_bar_menu_page.is_element_displayed(side_bar_menu_page.profile_icon)
    side_bar_menu_page.click_element(side_bar_menu_page.profile_icon)
    side_bar_menu_page.is_element_displayed(side_bar_menu_page.profile_tab)
    side_bar_menu_page.is_element_displayed(side_bar_menu_page.messages_tab)
    side_bar_menu_page.is_element_displayed(side_bar_menu_page.bookmarks_tab)
    side_bar_menu_page.is_element_displayed(side_bar_menu_page.analytics_tab)
    side_bar_menu_page.is_element_displayed(side_bar_menu_page.downloads_tab)
    side_bar_menu_page.is_element_displayed(side_bar_menu_page.help_feedback_tab)
    side_bar_menu_page.is_element_displayed(side_bar_menu_page.about_tab)
    side_bar_menu_page.is_element_displayed(side_bar_menu_page.dark_mode_tab)
    side_bar_menu_page.is_element_displayed(side_bar_menu_page.settings_tab)

    # Assertions for sidebar tab text values
    (
        profile_tab_text,
        messages_tab_text,
        bookmarks_tab_text,
        analytics_tab_text,
        downloads_tab_text,
        about_tab_text,
        settings_tab_text,
    ) = side_bar_menu_page.get_tab_texts(platform)

    assert profile_tab_text == PROFILE
    assert messages_tab_text == MESSAGES
    assert bookmarks_tab_text == BOOKMARKS
    assert analytics_tab_text == ANALYTICS
    assert downloads_tab_text == DOWNLOADS
    assert about_tab_text == ABOUT
    assert settings_tab_text == SETTINGS

    # Navigate to profile and validate profile page elements
    side_bar_menu_page.click_element(side_bar_menu_page.profile_tab)
    profile_page = ProfilePage()
    profile_page.wait_until_visible_with_retry(profile_page.edit_profile,Attempts.THREE,TimeOut.THREE_SECONDS)
    profile_page.is_element_displayed(profile_page.search_in_user_profile_icon)
    profile_page.is_element_displayed(profile_page.share_user_profile_icon)
    profile_page.is_element_displayed(profile_page.edit_profile)
    profile_page.is_element_displayed(login_page.home_create_post_button)
    profile_page.is_element_displayed(profile_page.following_label)
    profile_page.is_element_displayed(profile_page.followers_label)
    profile_page.is_element_displayed(profile_page.posts_tab)
    profile_page.is_element_displayed(profile_page.replies_tab)
    profile_page.is_element_displayed(profile_page.live_tab)
    profile_page.is_element_displayed(profile_page.gtok_tab)

    profile_page.wait_and_click_element(profile_page.home_button)






