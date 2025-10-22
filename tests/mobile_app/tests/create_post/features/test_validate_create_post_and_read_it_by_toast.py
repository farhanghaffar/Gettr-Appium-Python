import pytest

from tests.mobile_app.pages.base_page import BasePage
from tests.mobile_app.pages.create_post import CreatePost
from tests.mobile_app.utils.attempts import Attempts
from tests.mobile_app.utils.constants import POST_MESSAGE, TIMESTAMP
from tests.mobile_app.utils.timers import TimeOut


@pytest.mark.post_login
@pytest.mark.requires_login 
def test_validate_create_post_and_read_it_by_toast(app_driver, logger, platform):
    driver = app_driver["driver"]
    platform = app_driver["platform"]
    logger = app_driver["logger"]
    BasePage.init_base(driver, logger, platform)
    create_post = CreatePost()
    create_post.wait_until_visible_with_retry(create_post.home_button,Attempts.THREE,TimeOut.THREE_SECONDS)
    create_post.wait_and_click_element(create_post.home_button)
    create_post.click_element(create_post.home_create_post_button)
    create_post.click_element(create_post.create_post_option)
    create_post.handle_allow_full_access_alert_if_present(platform)

    post_content = POST_MESSAGE.format(TIMESTAMP)
    create_post.set_element_text(create_post.add_post_input, post_content)
    create_post.wait_for_content_to_load()

    logger.info("📝 Clicking on Post button...")
    create_post.click_element(create_post.post_button)

    logger.info("⏳ Waiting for post success popup...")
    create_post.wait_until_visible_with_retry(create_post.pop_up_locator_for_create_post, Attempts.FIVE,TimeOut.THREE_SECONDS)

    logger.info("👀 Looking for 'Read it' toast and clicking across platform...")
    create_post.click_read_it_across_platforms()

    logger.info("🔍 Validating post elements on feed...")
    create_post.validate_post_elements()

    logger.info("📖 Fetching post context text...")
    context_text = create_post.get_element_text_cross_platform(
        create_post.read_it_post_context_locator, platform
    )

    logger.info(f"📝 Checking if posted content is present in context: {post_content}")
    assert post_content in context_text, (f"❌ Expected content '{post_content}' not found in context: {context_text}")

    logger.info(f"✅✅✅ Post content '{post_content}' is correctly displayed in context menu.")

    logger.info("🏠 Navigating back to Home...")
    create_post.wait_and_click_element(create_post.home_button)


