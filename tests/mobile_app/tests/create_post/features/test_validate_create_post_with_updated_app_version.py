import pytest
from tests.mobile_app.pages.about_page import AboutPage
from tests.mobile_app.pages.base_page import BasePage
from tests.mobile_app.pages.create_post import CreatePost
from tests.mobile_app.pages.login_page import LoginPage
from tests.mobile_app.pages.posts_page import Posts
from tests.mobile_app.pages.profile_page import ProfilePage
from tests.mobile_app.pages.side_bar_menu_page import SideBarMenu
from tests.mobile_app.utils.attempts import Attempts
from tests.mobile_app.utils.constants import POST_MESSAGE, TIMESTAMP, \
    OLDER_VERSION, UPDATED_VERSION
from tests.mobile_app.utils.helpers import Helpers
from tests.mobile_app.utils.messages import VERSION_MISMATCH_ERROR, POST_CONTENT
from tests.mobile_app.utils.timers import TimeOut


@pytest.mark.core
@pytest.mark.post_login
@pytest.mark.requires_login
@pytest.mark.android_only
def test_create_post_and_validate_on_version_upgrade(app_driver, logger, platform):
    driver = app_driver["driver"]
    platform = app_driver["platform"]
    logger = app_driver["logger"]
    if platform=="android":
        pytest.skip("Skipping test for Android")
    BasePage.init_base(driver, logger, platform)
    login_page = LoginPage()
    create_post = CreatePost()
    create_post.wait_until_visible_with_retry(create_post.home_button, Attempts.THREE,TimeOut.THREE_SECONDS)
    create_post.wait_and_click_element(create_post.home_button)
    create_post.click_element(create_post.home_create_post_button)
    create_post.click_element(create_post.create_post_option)

    create_post.handle_allow_full_access_alert_if_present(platform)
    post_content = POST_MESSAGE.format(TIMESTAMP)
    create_post.set_element_text(create_post.add_post_input, post_content)
    create_post.wait_for_content_to_load()
    create_post.click_element(create_post.post_button)
    create_post.wait_until_visible_with_retry(create_post.pop_up_locator_for_create_post, Attempts.TEN,TimeOut.THREE_SECONDS)
    create_post.wait_until_invisible_with_retry(create_post.pop_up_locator_for_create_post)

    side_bar_menu_page = SideBarMenu()
    side_bar_menu_page.click_element(side_bar_menu_page.profile_icon)
    side_bar_menu_page.click_element(side_bar_menu_page.profile_tab)

    posts_page = Posts()
    post_locator = posts_page.latest_post(post_content)
    latest_post = posts_page.get_latest_post(post_locator, platform)
    assert post_content == latest_post, POST_CONTENT

    profile_page = ProfilePage()
    profile_page.click_element(profile_page.back_navigation_button)

    side_bar_menu_page.click_element(side_bar_menu_page.profile_icon)
    side_bar_menu_page.click_element(side_bar_menu_page.about_tab)

    about_page = AboutPage()
    app_version = about_page.get_app_version(platform)
    if platform == "android":
        assert OLDER_VERSION in app_version, VERSION_MISMATCH_ERROR.format(OLDER_VERSION, app_version)
    else:
        assert OLDER_VERSION in app_version, VERSION_MISMATCH_ERROR.format(OLDER_VERSION, app_version)

    Helpers.update_app(driver, platform)
    login_page.login_user()
    side_bar_menu_page.click_element(side_bar_menu_page.profile_icon)

    side_bar_menu_page.click_element(side_bar_menu_page.profile_tab)

    posts_page = Posts()
    post_locator = posts_page.latest_post(post_content)
    latest_post_on_upgraded_version = posts_page.get_latest_post(post_locator, platform)
    assert post_content == latest_post_on_upgraded_version, POST_CONTENT

    profile_page.click_element(profile_page.back_navigation_button)
    side_bar_menu_page.click_element(side_bar_menu_page.profile_icon)
    side_bar_menu_page.click_element(side_bar_menu_page.about_tab)
    upgraded_app_version = about_page.get_app_version(platform)
    assert UPDATED_VERSION in upgraded_app_version, VERSION_MISMATCH_ERROR.format(OLDER_VERSION, app_version)
    about_page.wait_and_click_element(about_page.home_button)
