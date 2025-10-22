import pytest

from tests.mobile_app.pages.base_page import BasePage
from tests.mobile_app.pages.create_post import CreatePost
from tests.mobile_app.pages.posts_page import Posts
from tests.mobile_app.pages.profile_page import ProfilePage
from tests.mobile_app.pages.side_bar_menu_page import SideBarMenu
from tests.mobile_app.utils.attempts import Attempts
from tests.mobile_app.utils.constants import POST_MESSAGE, TIMESTAMP, \
     VIDEO_NAME
from tests.mobile_app.utils.helpers import Helpers
from tests.mobile_app.utils.messages import  PREVIEW_BUTTON, \
    LATEST_VIDEO_POST, SUCCESSFULLY_DELETED, DELETED_POST
from tests.mobile_app.utils.timers import TimeOut


@pytest.mark.requires_login
def test_create_gtok_post_and_and_then_delete_successfully(app_driver, logger, platform):
    driver = app_driver["driver"]
    platform = app_driver["platform"]
    logger = app_driver["logger"]

    BasePage.init_base(driver, logger, platform)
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
    create_post.click_if_visible(create_post.cancel_option)

    if platform == 'android':
        create_post.handle_media_access_permission(platform)

    create_post.handle_allow_full_access_alert_if_present(platform)

    create_post.click_element(create_post.video_to_upload)
    create_post.click_element(create_post.save_video_button)
    create_post.wait_until_visible_with_retry(create_post.preview_video_button,Attempts.FIVE,TimeOut.THREE_SECONDS)
    preview_video_button = create_post.get_element(create_post.preview_video_button)
    assert preview_video_button.is_displayed(), PREVIEW_BUTTON

    create_post.click_element(create_post.post_gtok_button)
    create_post.wait_until_visible_with_retry(create_post.pop_up_locator, Attempts.FORTY,TimeOut.THREE_SECONDS)
    create_post.wait_until_invisible_with_retry(create_post.pop_up_locator)
    side_bar_menu_page = SideBarMenu()
    side_bar_menu_page.click_element(side_bar_menu_page.profile_icon)
    side_bar_menu_page.click_element(side_bar_menu_page.profile_tab)

    posts_page = Posts()
    video_post_locator = posts_page.latest_video_post(post_content)
    latest_post = posts_page.wait_until_visible_with_retry(video_post_locator, Attempts.TEN,TimeOut.THREE_SECONDS)
    assert latest_post.is_displayed(), LATEST_VIDEO_POST
    posts_page.click_element(video_post_locator)
    posts_page.wait_until_visible_with_retry(posts_page.video_menu, Attempts.TEN,TimeOut.THREE_SECONDS)
    posts_page.wait_and_click_element(posts_page.video_menu)
    posts_page.click_element(posts_page.delete_video)
    posts_page.wait_and_click_element(posts_page.confirm_delete_video)
    profile_page = ProfilePage()
    text = profile_page.fetch_post_popup_text(platform, posts_page.deleted_post)
    profile_page.click_element(posts_page.home_button)
    assert text == SUCCESSFULLY_DELETED

    side_bar_menu_page.click_element(side_bar_menu_page.profile_icon)
    side_bar_menu_page.click_element(side_bar_menu_page.profile_tab)

    post_locator = posts_page.wait_until_invisible_with_retry(video_post_locator, 7)
    post_visible = posts_page.is_element_visible(post_locator, timeout=5)
    assert not post_visible, DELETED_POST
    posts_page.click_element(posts_page.home_button)