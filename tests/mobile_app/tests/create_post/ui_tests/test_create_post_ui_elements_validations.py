import pytest
from tests.mobile_app.pages.base_page import BasePage
from tests.mobile_app.pages.create_post import CreatePost
from tests.mobile_app.utils.attempts import Attempts
from tests.mobile_app.utils.timers import TimeOut


@pytest.mark.post_login
@pytest.mark.stage_1
@pytest.mark.ui
@pytest.mark.requires_login
def test_create_post_ui_validations(app_driver, logger, platform):
    driver = app_driver["driver"]
    platform = app_driver["platform"]
    logger = app_driver["logger"]
    BasePage.init_base(driver, logger, platform)
    create_post = CreatePost()
    create_post.wait_until_visible_with_retry(create_post.home_button, Attempts.THREE,TimeOut.THREE_SECONDS)
    create_post.wait_and_click_element(create_post.home_button)
    create_post_home_button = create_post.get_element(create_post.home_create_post_button)
    assert create_post_home_button.is_displayed(), "❌ Create Post button not visible"
    logger.info("✅ Create Post button is displayed")
    create_post.click_element(create_post.home_create_post_button)
    logger.info("👉 Clicked on Create Post button")

    # --- Step 2: Validate create post options ---
    logger.info("🔎 Validating Create Post options")
    create_post_option = create_post.get_element(create_post.create_post_option)
    assert create_post_option.is_displayed(), "❌ Create Post option not visible"
    logger.info("✅ Create Post option is displayed")

    create_gtok_post_option = create_post.get_element(create_post.create_gtok_post_option)
    assert create_gtok_post_option.is_displayed(), "❌ Create Gtok Post option not visible"
    logger.info("✅ Create Gtok Post option is displayed")

    ask_a_question_option = create_post.get_element(create_post.ask_a_question_option)
    assert ask_a_question_option.is_displayed(), "❌ Ask a Question option not visible"
    logger.info("✅ Ask a Question option is displayed")

    cancel_option = create_post.get_element(create_post.cancel_option)
    assert cancel_option.is_displayed(), "❌ Cancel option not visible"
    logger.info("✅ Cancel option is displayed")

    create_post_option.click()
    logger.info("clicked on the create post option")

    create_post.handle_allow_full_access_alert_if_present(platform)

    input_field = create_post.get_element(create_post.add_post_input)
    input_field.is_displayed(), "❌ post input not visible"
    logger.info("✅ Post input is displayed")


    # Cancel button
    cancel_button = create_post.get_element(create_post.cancel_button)
    assert cancel_button.is_displayed(), "❌ Cancel button not visible"
    logger.info("✅ Cancel button is displayed")

    # Post button
    post_button = create_post.get_element(create_post.post_button)
    assert post_button.is_displayed(), "❌ Post button not visible"
    logger.info("✅ Post button is displayed")

    # Write with AI text
    write_with_ai_text = create_post.get_element(create_post.write_with_ai_text)
    assert write_with_ai_text.is_displayed(), "❌ Write with AI text not visible"
    logger.info("✅ Write with AI text is displayed")

    # Write and modify content heading
    write_and_modify_content_heading = create_post.get_element(create_post.write_and_modify_content_heading)
    assert write_and_modify_content_heading.is_displayed(), "❌ Write and Modify Content heading not visible"
    logger.info("✅ Write and Modify Content heading is displayed")

    # Post count label
    post_count_label = create_post.get_element(create_post.post_count_label)
    assert post_count_label.is_displayed(), "❌ Post count label not visible"
    logger.info("✅ Post count label is displayed")

    create_post.validate_post_creation_ui(logger)
    logger.info("🎉 Post creation UI validations completed successfully ✅")
    create_post.click_element(create_post.cancel_button)
    create_post.wait_and_click_element(create_post.home_button)











