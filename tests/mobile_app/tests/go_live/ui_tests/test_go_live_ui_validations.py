import pytest
from tests.mobile_app.pages.base_page import BasePage
from tests.mobile_app.pages.create_post import CreatePost
from tests.mobile_app.pages.go_live_page import GoLivePage
from tests.mobile_app.utils.attempts import Attempts
from tests.mobile_app.utils.timers import TimeOut


@pytest.mark.post_login
@pytest.mark.order("last")
@pytest.mark.ui
@pytest.mark.requires_login
def test_go_live_ui_validations(app_driver, logger, platform):
    if platform == "android":
        pytest.skip("Skipping test for android")
    driver = app_driver["driver"]
    platform = app_driver["platform"]
    logger = app_driver["logger"]
    BasePage.init_base(driver, logger, platform)
    create_post = CreatePost()
    create_post.wait_until_visible_with_retry(create_post.home_button,Attempts.THREE,TimeOut.THREE_SECONDS)
    create_post.wait_and_click_element(create_post.home_button)

    logger.info("=== TEST START: Go Live UI Validation ===")

    # --- Step 1: Open create post ---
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

    go_live_page = GoLivePage()
    go_live_option = go_live_page.get_element(go_live_page.go_live_option)
    assert go_live_option.is_displayed(), "❌ Go Live option not visible"
    logger.info("✅ Go Live option is displayed")

    # --- Step 3: Click Go Live ---
    go_live_option.click()
    logger.info("👉 Clicked on Go Live option")

    # --- Step 4: Handle system alerts if any ---
    go_live_page.handle_alert_if_present(platform)
    go_live_page.handle_alert_if_present(platform)
    logger.info("✅ Handled alerts if present")

    # --- Step 5: Validate mandatory Go Live elements ---
    logger.info("🔎 Validating mandatory Go Live UI elements")

    go_live_page.wait_until_visible_with_retry(go_live_page.mic_icon,Attempts.TEN,TimeOut.THREE_SECONDS)
    mic_icon = go_live_page.get_element(go_live_page.mic_icon)
    assert mic_icon.is_displayed(), "❌ Mic icon not visible"
    logger.info("✅ Mic icon is displayed")

    chat_icon = go_live_page.get_element(go_live_page.chat_icon)
    assert chat_icon.is_displayed(), "❌ Chat icon not visible"
    logger.info("✅ Chat icon is displayed")

    flip_camera_icon = go_live_page.get_element(go_live_page.flip_camera_icon)
    assert flip_camera_icon.is_displayed(), "❌ Flip Camera icon not visible"
    logger.info("✅ Flip Camera icon is displayed")

    go_live_btn = go_live_page.get_element(go_live_page.go_live_button)
    assert go_live_btn.is_displayed(), "❌ Go Live button not visible"
    logger.info("✅ Go Live button is displayed")

    # --- Step 6: Log optional Go Live elements ---
    logger.info("🔎 Checking optional Go Live UI elements (soft checks)")
    go_live_page.verify_element_visibility(go_live_page.post_notification, "Test Post Notification")
    go_live_page.verify_element_visibility(go_live_page.food, "Food")
    go_live_page.verify_element_visibility(go_live_page.tech, "Tech")
    go_live_page.verify_element_visibility(go_live_page.business, "Business")

    logger.info("🎉 Go Live UI test completed successfully — all validations passed ✅")
    logger.info("=============== TEST END: Go Live UI Validation ✅ ================")

    go_live_page.wait_and_click_element(go_live_page.go_live_edit_option)
    logger.info("======== Starting edit button ui validation✅ =========")
    go_live_page.validate_edit_all_elements_visibility()
    logger.info("========  ✅✅Completed edit button ui validation✅ ========")
    go_live_page.click_element(go_live_page.cancel_button)
    go_live_page.wait_and_click_element(go_live_page.go_back)
    create_post.wait_and_click_element(create_post.home_button)





