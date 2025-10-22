import os
import pytest

from tests.mobile_app.pages.base_page import BasePage
from tests.mobile_app.pages.create_post import CreatePost
from tests.mobile_app.utils.attempts import Attempts
from tests.mobile_app.utils.timers import TimeOut


@pytest.mark.post_login
@pytest.mark.stage_1
@pytest.mark.requires_login
def test_open_gif_ui_and_validate_elements(app_driver, logger, platform):
    driver = app_driver["driver"]
    platform = app_driver["platform"]
    logger = app_driver["logger"]
    BasePage.init_base(driver, logger, platform)
    create_post = CreatePost()

    create_post.wait_until_visible_with_retry(create_post.home_button, Attempts.THREE,TimeOut.THREE_SECONDS)
    create_post.wait_and_click_element(create_post.home_button)
    create_post.click_element(create_post.home_create_post_button)
    create_post.click_element(create_post.create_post_option)
    create_post.wait_for_content_to_load(TimeOut.FIVE_SECONDS)

    create_post.wait_until_visible_with_retry(create_post.gif_option, Attempts.THREE,TimeOut.THREE_SECONDS)
    username = os.getenv("USERNAME")
    if "alex" in username:
        create_post.click_element(create_post.gif_option_with_video_generator)
    else:
        create_post.click_element(create_post.gif_option)
    logger.info("✓ GIF option clicked successfully")

    create_post.validate_gif_ui_elements()
    logger.info("✓ GIF UI elements validated successfully")
   


