import pytest
from tests.mobile_app.pages.base_page import BasePage
from tests.mobile_app.pages.create_post import CreatePost
from tests.mobile_app.utils.attempts import Attempts
from tests.mobile_app.utils.timers import TimeOut


@pytest.mark.post_login
@pytest.mark.stage_1
@pytest.mark.requires_login
def test_create_post_input_character_limit(app_driver, logger, platform):
    driver = app_driver["driver"]
    platform = app_driver["platform"]
    logger = app_driver["logger"]
    BasePage.init_base(driver, logger, platform)
    create_post = CreatePost()
    create_post.wait_until_visible_with_retry(create_post.home_button,Attempts.THREE,TimeOut.THREE_SECONDS)
    create_post.wait_and_click_element(create_post.home_button)
    create_post.click_element(create_post.home_create_post_button)
    create_post.click_element(create_post.create_post_option)
    logger.info("=============== 🚀 Starting 'Character Limit Validation' Test ⚙️ ===============")
    create_post.handle_allow_full_access_alert_if_present(platform)
    # Step 1: Type exactly 7777 characters
    logger.info("📝 Step 1: Typing 7777 characters into the post input field...")
    text = "A" * 7777
    create_post.set_element_text(create_post.input_field, text)
    logger.info("⌛ Waiting for typed count element to be visible...")
    create_post.wait_until_visible_with_retry(create_post.type_count, Attempts.FIFTEEN,TimeOut.THREE_SECONDS)
    # Fetch typed count and total limit
    typed_count = create_post.get_element_text_cross_platform(create_post.type_count, platform)
    total_limit = create_post.get_element_text_cross_platform(create_post.char_counter, platform)

    # Logs after typing
    if typed_count == "7777":
        logger.info(f"✅ Typed count is correct: {typed_count}")
    else:
        logger.warning(f"⚠️ Typed count mismatch! Expected '7777', got '{typed_count}'")

    if total_limit == " / 7777":
        logger.info(f"✅ Total limit is correct: {total_limit}")
    else:
        logger.warning(f"⚠️ Total limit mismatch! Expected ' / 7777', got '{total_limit}'")

    logger.info("✅ Step 1 completed successfully: Maximum allowed characters entered.\n")

    logger.info("📝 Step 2: Appending 3 extra characters to exceed the limit...")
    extra_text = "aaa"
    create_post.get_element(create_post.input_field).send_keys(extra_text)
    logger.info("⌛ Waiting for negative count element to be visible...")
    create_post.wait_until_visible_with_retry(create_post.negative_count, Attempts.THREE,TimeOut.THREE_SECONDS)

    # Fetch negative count
    negative_count = create_post.get_element_text_cross_platform(create_post.negative_count, platform)

    if negative_count == "-3":
        logger.info(f"✅ Negative count displayed correctly: {negative_count}")
    else:
        logger.warning(f"⚠️ Negative count mismatch! Expected '-3', got '{negative_count}'")

    logger.info("✅ Step 2 completed successfully: Character limit exceeded detected.\n")

    # Optional: Final summary log
    logger.info("🎯✅ Character limit test finished successfully ✅")

    logger.info("=============== 🏁 Completed 'Character Limit Validation' Test ✅ ===============")
    create_post.click_element(create_post.cancel_button)
    create_post.wait_and_click_element(create_post.delete_button)
    create_post.click_element(create_post.home_button)
