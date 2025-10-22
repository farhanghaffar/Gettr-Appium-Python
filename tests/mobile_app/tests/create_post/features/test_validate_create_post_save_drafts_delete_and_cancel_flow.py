import pytest

from tests.mobile_app.pages.base_page import BasePage
from tests.mobile_app.pages.create_post import CreatePost
from tests.mobile_app.utils.attempts import Attempts
from tests.mobile_app.utils.constants import POST
from tests.mobile_app.utils.timers import TimeOut


@pytest.mark.stage_1
@pytest.mark.requires_login
def test_create_post_save_as_draft_delete_and_cancel_flow(app_driver, logger, platform):
    driver = app_driver["driver"]
    platform = app_driver["platform"]
    logger = app_driver["logger"]
    BasePage.init_base(driver, logger, platform)
    create_post = CreatePost()
    create_post.wait_until_visible_with_retry(create_post.home_button, Attempts.THREE,TimeOut.THREE_SECONDS)
    create_post.wait_and_click_element(create_post.home_button)
    create_post.click_element(create_post.home_create_post_button)
    create_post.click_element(create_post.create_post_option)
    create_post.wait_for_content_to_load(TimeOut.THREE_SECONDS)
    create_post.set_element_text(create_post.input_field, POST)
    create_post.wait_for_content_to_load()

    logger.info(f"Entered :{POST} in the field")
    create_post.click_element(create_post.cancel_button)
    logger.info("✅clicked on cancel button")

    delete_button = create_post.get_element(create_post.delete_button)
    assert delete_button.is_displayed()
    logger.info("✅delete option displayed")
    save_to_drafts_button = create_post.get_element(create_post.save_to_drafts)
    assert save_to_drafts_button.is_displayed()
    logger.info("✅save to drafts option displayed")

    cancel_option = create_post.get_element(create_post.cancel_option)
    assert cancel_option.is_displayed()
    logger.info("✅cancel option displayed")

    create_post.click_element(create_post.save_to_drafts)
    logger.info("✅clicked on save to drafts")

    create_post.wait_until_visible_with_retry(create_post.pop_up_locator_for_save_to_draft_post, Attempts.FIVE,TimeOut.THREE_SECONDS)
    create_post.wait_until_invisible_with_retry(create_post.pop_up_locator_for_save_to_draft_post, Attempts.TEN)
    create_post.click_element(create_post.home_create_post_button)
    create_post.click_element(create_post.create_post_option)
    create_post.wait_for_content_to_load(TimeOut.TWO_SECONDS)
    input_field = create_post.get_element(create_post.input_field)
    if platform == "ios":
        typed_post_value = input_field.get_attribute("value")
    else:
        typed_post_value = input_field.get_attribute("text")
    assert typed_post_value == POST, f"post input mismatch: expected '#{POST} ', got '{typed_post_value}'"
    logger.info("✅✅Successfully validates that save to drafts posts exits on input field")

    create_post.click_element(create_post.cancel_button)
    logger.info("✅clicked on cancel button")
    delete_button = create_post.get_element(create_post.delete_button)
    assert delete_button.is_displayed()
    logger.info("✅delete option displayed")
    save_to_drafts_button = create_post.get_element(create_post.save_to_drafts)
    assert save_to_drafts_button.is_displayed()
    logger.info("✅save to drafts option displayed")

    create_post.click_element(create_post.delete_button)
    logger.info("✅clicked on delete option")
    create_post.click_element(create_post.home_create_post_button)
    create_post.click_element(create_post.create_post_option)
    create_post.wait_for_content_to_load(TimeOut.TWO_SECONDS)

    input_field = create_post.get_element(create_post.input_field)
    if platform == "ios":
        typed_delete_post_value = input_field.get_attribute("value")
    else:
        typed_delete_post_value = input_field.get_attribute("text")
    assert typed_delete_post_value in (None, ""), (f"input mismatch: expected empty or None, got '{typed_delete_post_value}'")
    logger.info("✅✅Successfully validates that delete post does not exits on input field")

    create_post.set_element_text(create_post.input_field, POST)
    create_post.wait_for_content_to_load()

    logger.info(f"Entered :{POST} in the field")
    create_post.click_element(create_post.cancel_button)
    logger.info("✅clicked on cancel button")

    delete_button = create_post.get_element(create_post.delete_button)
    assert delete_button.is_displayed()
    logger.info("✅ delete option displayed")
    
    save_to_drafts_button = create_post.get_element(create_post.save_to_drafts)
    assert save_to_drafts_button.is_displayed()
    logger.info("✅save to drafts option displayed")

    cancel_option = create_post.get_element(create_post.cancel_option)
    assert cancel_option.is_displayed()
    logger.info("✅cancel option displayed")

    create_post.click_element(create_post.cancel_option)
    input_field = create_post.get_element(create_post.input_field)
    if platform == "ios":
        typed_cancel_post_value = input_field.get_attribute("value")
    else:
        typed_cancel_post_value = input_field.get_attribute("text")
    assert typed_cancel_post_value == POST, f"Hashtag input mismatch: expected '{POST}', got '{typed_cancel_post_value}'"
    logger.info("✅✅Successfully validates that cancel post values persist on input field")
    create_post.click_element(create_post.cancel_button)
    create_post.click_element(create_post.delete_button)
