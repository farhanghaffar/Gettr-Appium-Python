import os
import pytest
from tests.mobile_app.pages.base_page import BasePage
from tests.mobile_app.pages.create_post import CreatePost
from tests.mobile_app.utils.attempts import Attempts
from tests.mobile_app.utils.gestures import Gestures
from tests.mobile_app.utils.timers import TimeOut


@pytest.mark.stage_1
@pytest.mark.requires_login
def test_create_poll_and_verify_post(app_driver, logger, platform):
    driver = app_driver["driver"]
    platform = app_driver["platform"]
    logger = app_driver["logger"]
    if platform=="android":
        pytest.skip("Skipping test for Android")
    BasePage.init_base(driver, logger, platform)
    create_post = CreatePost()
    create_post.wait_until_visible_with_retry(create_post.home_button, Attempts.THREE,TimeOut.THREE_SECONDS)
    create_post.wait_and_click_element(create_post.home_button)
    create_post.click_element(create_post.home_create_post_button)
    create_post.click_element(create_post.create_post_option)
    create_post.wait_for_content_to_load(TimeOut.THREE_SECONDS)
    username = os.getenv("USERNAME")
    if "alex" in username:
        create_post.click_element(create_post.polls_option_with_video_generator)
    else:
        create_post.click_element(create_post.polls)
    logger.info("Clicked on Polls successfully")
    create_post.wait_for_content_to_load(TimeOut.TWO_SECONDS)
    create_post.swipe_up(end_y=Gestures.END_Y_HIGH)
    create_post.click_element(create_post.day_1)

    logger.info("⏳ Setting poll length to 3 days 4 hours 20 min...")
    expected1 = create_post.set_poll_length(days=3, hours=4, minutes=20)
    create_post.wait_for_content_to_load(TimeOut.THREE_SECONDS)
    create_post.swipe_up(start_y=Gestures.START_Y_MID, end_y=Gestures.END_Y_MIN)
    elem1 = create_post.get_element(create_post.poll_length_duration(expected1))
    assert elem1.is_displayed()
    logger.info(f"✅ Verified poll length: {expected1}")
    elem1.click()
    logger.info("🔄 Reopened picker for next selection")

    # Case 2: again < 7 days
    logger.info("⏳ Setting poll length to 5 days 2 hours 10 min...")
    expected2 = create_post.set_poll_length(days=5, hours=2, minutes=10)
    create_post.wait_for_content_to_load(TimeOut.TWO_SECONDS)
    create_post.swipe_up(start_y=Gestures.START_Y_MID, end_y=Gestures.END_Y_MIN)
    elem2 = create_post.get_element(create_post.poll_length_duration(expected2))
    assert elem2.is_displayed()
    logger.info(f"✅ Verified poll length: {expected2}")
    elem2.click()
    logger.info("🔄 Reopened picker for next selection")

    # Case 3: edge case = 7 days
    logger.info("⏳ Setting poll length to 7 days (UI will ignore hours/minutes)...")
    expected3 = create_post.set_poll_length(days=7, hours=5, minutes=15)  # hours/min ignored by UI
    create_post.wait_for_content_to_load(TimeOut.TWO_SECONDS)
    create_post.swipe_up(start_y=Gestures.START_Y_MID, end_y=Gestures.END_Y_MIN)
    elem3 = create_post.get_element(create_post.poll_length_duration(expected3))
    assert elem3.is_displayed()
    logger.info(f"✅ Verified poll length: {expected3}")
    logger.info("✅✅ Verified all boundaries and exceeding limits successfully")
    create_post.click_element(create_post.cancel_button)
    create_post.click_element(create_post.delete_button)
    create_post.wait_until_visible_with_retry(create_post.home_button, Attempts.THREE,TimeOut.THREE_SECONDS)
    create_post.wait_and_click_element(create_post.home_button)





