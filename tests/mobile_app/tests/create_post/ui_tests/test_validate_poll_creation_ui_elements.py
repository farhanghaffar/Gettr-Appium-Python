import os
import pytest
from tests.mobile_app.pages.base_page import BasePage
from tests.mobile_app.pages.create_post import CreatePost
from tests.mobile_app.utils.attempts import Attempts
from tests.mobile_app.utils.timers import TimeOut


@pytest.mark.ui
@pytest.mark.stage_1
@pytest.mark.requires_login
def test_validate_poll_creation_ui(app_driver, logger, platform):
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
    username = os.getenv("USERNAME")
    if "alex" in username:
        if platform == "ios":
            create_post.wait_and_click_element(create_post.polls_option_with_video_generator)
        else:
            create_post.wait_and_click_element(create_post.create_polls_in_psot)
    else:
        create_post.wait_and_click_element(create_post.polls)
    # logger.info("🎉Starting polls ui validation ✅")
    create_post.validate_poll_creation_ui(platform)

    # logger.info("🎉 poll creation UI validations completed successfully ✅")

    create_post.click_element(create_post.cancel_button)
    if platform == "ios":
        create_post.click_element(create_post.delete_button)
    create_post.wait_and_click_element(create_post.home_button)