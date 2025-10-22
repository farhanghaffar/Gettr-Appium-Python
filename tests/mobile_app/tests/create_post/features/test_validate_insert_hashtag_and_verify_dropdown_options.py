import os
import pytest
from tests.mobile_app.pages.create_post import CreatePost
from tests.mobile_app.utils.attempts import Attempts
from tests.mobile_app.utils.constants import  HASHTAG_KEYWORD
from tests.mobile_app.utils.timers import TimeOut

@pytest.mark.stage_1
@pytest.mark.requires_login
def test_insert_hashtag_and_verify_dropdown(app_driver,logger, platform):
    create_post = CreatePost()
    create_post.wait_until_visible_with_retry(create_post.home_button, Attempts.THREE,TimeOut.THREE_SECONDS)
    create_post.wait_and_click_element(create_post.home_button)
    create_post.click_element(create_post.home_create_post_button)
    create_post.click_element(create_post.create_post_option)
    create_post.wait_for_content_to_load(TimeOut.THREE_SECONDS)
    username = os.getenv("USERNAME")
    if "alex" in username:
        create_post.click_element(create_post.hashtag_option_with_video_generator)
    else:
        create_post.click_element(create_post.hashtag_option)
    logger.info("✓ Hashtag option clicked successfully")

    hashtag_options = create_post.get_elements(create_post.dropdown_options)
    assert len(hashtag_options) > 0, "No hashtag dropdown options found"
    logger.info(f"✓ Found {len(hashtag_options)} hashtag options in dropdown")

    create_post.set_element_text(create_post.input_field, HASHTAG_KEYWORD)
    logger.info(f"Typed '{HASHTAG_KEYWORD}' in hashtag input field")

    keyword_dropdown = create_post.hashtag_with_key_value(HASHTAG_KEYWORD)
    create_post.click_element(keyword_dropdown)
    logger.info(f"✓ Selected hashtag '#{HASHTAG_KEYWORD}' from dropdown")

    selected_hashtags = create_post.get_element(create_post.input_field)
    if platform == "ios":
        selected_value = selected_hashtags.get_attribute("value")
    else:
        selected_value = selected_hashtags.get_attribute("text")
    assert selected_value == f"#{HASHTAG_KEYWORD}", f"Hashtag input mismatch: expected '#{HASHTAG_KEYWORD} ', got '{selected_value}'"
    logger.info(f"✓ Hashtag '#{HASHTAG_KEYWORD}' correctly appears in input field")
    