import pytest

from tests.mobile_app.pages.base_page import BasePage
from tests.mobile_app.pages.create_post import CreatePost
from tests.mobile_app.pages.posts_page import Posts
from tests.mobile_app.pages.profile_page import ProfilePage
from tests.mobile_app.pages.side_bar_menu_page import SideBarMenu
from tests.mobile_app.utils.attempts import Attempts
from tests.mobile_app.utils.constants import POST_MESSAGE, TIMESTAMP, POST_EDIT_MESSAGE
from tests.mobile_app.utils.messages import POST_CONTENT, SUCCESSFULLY_SAVED
from tests.mobile_app.utils.timers import TimeOut

@pytest.mark.requires_login
@pytest.mark.post_login
@pytest.mark.stage_1
def test_create_post_and_then_update_post_successfully(app_driver, logger, platform):
    driver = app_driver["driver"]
    platform = app_driver["platform"]
    logger = app_driver["logger"]
    BasePage.init_base(driver, logger, platform)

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
    profile_page = ProfilePage()
    post_locator = posts_page.latest_post(post_content)
    latest_post = posts_page.get_latest_post(post_locator, platform)
    assert post_content == latest_post, POST_CONTENT

    posts_page.click_element(posts_page.menu)
    posts_page.click_element(posts_page.edit_post)
    edit_content = POST_EDIT_MESSAGE.format(TIMESTAMP)
    edit_locator = posts_page.edit_post_locator(post_content)
    posts_page.clear_and_set_text(edit_locator, edit_content)
    posts_page.click_element(posts_page.save_post)
    text = profile_page.fetch_post_popup_text(platform, posts_page.saved_post)
    assert text == SUCCESSFULLY_SAVED
    edit_post_locator = posts_page.latest_updated_post(edit_content)
    updated_post = posts_page.get_latest_post(edit_post_locator, platform)
    assert f"{edit_content} (Edited)" == updated_post, POST_CONTENT
    posts_page.wait_and_click_element(posts_page.home_button)
