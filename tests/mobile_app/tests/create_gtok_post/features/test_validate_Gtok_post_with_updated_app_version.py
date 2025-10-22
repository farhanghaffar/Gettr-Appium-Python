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
    OLDER_VERSION, UPDATED_VERSION, VIDEO_NAME
from tests.mobile_app.utils.helpers import Helpers
from tests.mobile_app.utils.messages import VERSION_MISMATCH_ERROR, PREVIEW_BUTTON, \
    LATEST_VIDEO_POST
from tests.mobile_app.utils.timers import TimeOut


@pytest.mark.core
@pytest.mark.requires_login
def test_create_gtok_post_and_validate_on_version_upgrade(app_driver, logger, platform):
    if platform == 'ios':
        pytest.skip("Test runs on ios only") 
    driver = app_driver["driver"]
    platform = app_driver["platform"]
    logger = app_driver["logger"]
    BasePage.init_base(driver, logger, platform)
    login_page = LoginPage()

    post_content = POST_MESSAGE.format(TIMESTAMP)
    create_post = CreatePost()
    create_post.wait_until_visible_with_retry(create_post.home_button,Attempts.FIVE,TimeOut.THREE_SECONDS)
    create_post.wait_and_click_element(create_post.home_button)
    create_post.click_element(create_post.home_create_post_button)
    create_post.wait_and_click_element(create_post.create_gtok_post_option)
    describe_video_input = create_post.get_element(create_post.describe_video_input)
    describe_video_input.click()
    create_post.set_element_text(create_post.describe_video_input, post_content)
    video_file = Helpers.get_asset_path(VIDEO_NAME)

    create_post.push_video_to_android(video_file)
    create_post.click_element(create_post.select_video)

    create_post.handle_allow_full_access_alert_if_present(platform)

    create_post.click_element(create_post.video_to_upload)
    create_post.click_element(create_post.save_video_button)
    side_bar_menu_page = SideBarMenu()
    create_post.wait_until_visible_with_retry(create_post.preview_video_button,Attempts.TEN,TimeOut.THREE_SECONDS)
    preview_video_button = create_post.get_element(create_post.preview_video_button)
    assert preview_video_button.is_displayed(), PREVIEW_BUTTON
    create_post.click_element(create_post.post_gtok_button)
    create_post.wait_until_visible_with_retry(create_post.pop_up_locator, Attempts.FORTY,TimeOut.THREE_SECONDS)
    create_post.wait_until_invisible_with_retry(create_post.pop_up_locator)
    side_bar_menu_page.click_element(side_bar_menu_page.profile_icon)
    side_bar_menu_page.click_element(side_bar_menu_page.profile_tab)

    posts_page = Posts()
    video_post_locator = posts_page.latest_video_post(post_content)
    latest_post = posts_page.wait_until_visible_with_retry(video_post_locator, Attempts.FIVE,TimeOut.THREE_SECONDS)
    assert latest_post.is_displayed(), LATEST_VIDEO_POST

    profile_page = ProfilePage()
    profile_page.click_element(profile_page.back_navigation_button)
    side_bar_menu_page.click_element(side_bar_menu_page.profile_icon)
    side_bar_menu_page.click_element(side_bar_menu_page.about_tab)

    about_page = AboutPage()
    app_version = about_page.get_app_version(platform)
    if platform == "android":
        assert OLDER_VERSION in app_version, VERSION_MISMATCH_ERROR.format(OLDER_VERSION, app_version)
    else:
        assert UPDATED_VERSION in app_version, VERSION_MISMATCH_ERROR.format(OLDER_VERSION, app_version)

    Helpers.update_app(driver, platform)
    login_page.wait_until_visible_with_retry(login_page.dont_allow_notification_button)
    login_page.wait_and_click_element(login_page.dont_allow_notification_button)
    login_page.login_user()
    side_bar_menu_page.click_element(side_bar_menu_page.profile_icon)
    side_bar_menu_page.click_element(side_bar_menu_page.profile_tab)
    posts_page = Posts()
    video_post_locator = posts_page.latest_video_post(post_content)
    latest_post = posts_page.wait_until_visible_with_retry(video_post_locator, Attempts.TEN,TimeOut.THREE_SECONDS)
    assert latest_post.is_displayed(), LATEST_VIDEO_POST
    profile_page.click_element(profile_page.back_navigation_button)
    side_bar_menu_page.click_element(side_bar_menu_page.profile_icon)
    side_bar_menu_page.click_element(side_bar_menu_page.about_tab)

    upgraded_app_version = about_page.get_app_version(platform)
    assert UPDATED_VERSION in upgraded_app_version, VERSION_MISMATCH_ERROR.format(OLDER_VERSION, app_version)
    about_page.click_element(about_page.home_button)