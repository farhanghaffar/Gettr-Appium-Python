import pytest
import allure
from tests.mobile_app.pages.home_page import HomePage
from tests.mobile_app.pages.live_page import LivePage
from tests.mobile_app.utils.attempts import Attempts
from tests.mobile_app.utils.timers import TimeOut


@allure.epic("Smoke Tests")
@allure.feature("Home Page Module")
@allure.story("Home Page Validation")
@pytest.mark.core
@pytest.mark.post_login
@pytest.mark.order("last")
@pytest.mark.local
@pytest.mark.stage_1
@pytest.mark.requires_login
def test_live_video_is_working_as_expected(app_driver, logger, platform):
    # Skip test
    if platform == 'android':
        pytest.skip("Test runs on iOS only")
    driver = app_driver["driver"]
    platform = app_driver["platform"]
    logger = app_driver["logger"]

    # Initialize BasePage with driver, logger, and platform
    from tests.mobile_app.pages.base_page import BasePage
    BasePage.init_base(driver, logger, platform)
    home_page = HomePage()
    live_page = LivePage()
    home_page.wait_until_visible_with_retry(home_page.home_button,Attempts.THREE,TimeOut.THREE_SECONDS)
    home_page.wait_and_click_element(home_page.home_button)
    live_btn = home_page.get_element(home_page.live_button)
    assert live_btn.is_displayed(), "Live button is not displayed"

    live_btn.click()

    home_page.wait_until_visible_with_retry(live_page.livestreams_menu_button,Attempts.THREE,TimeOut.THREE_SECONDS)
    home_page.wait_and_click_element(live_page.livestreams_menu_button)

    home_page.wait_until_visible_with_retry(live_page.livestreams_for_you,Attempts.THREE,TimeOut.THREE_SECONDS)
    home_page.wait_and_click_element(live_page.livestreams_for_you)

    # Open first livestream video
    livestream_videos = home_page.get_elements(live_page.livestream_videos)
    livestream_videos[0].click()
    home_page.handle_alert_if_present(platform)
    home_page.handle_alert_if_present(platform)
    home_page.handle_alert_if_present(platform)
    home_page.handle_alert_if_present(platform)
    home_page.wait_until_visible_with_retry(live_page.live_views_element,Attempts.FIFTEEN,TimeOut.THREE_SECONDS)
    home_page.click_element(live_page.live_views_element)

    # Validate essential video control icons are displayed
    home_page.is_element_displayed(live_page.comment_icon)
    logger.info(f"✅Found comment icon")
    home_page.is_element_displayed(live_page.full_screen_icon)
    logger.info(f"✅Found full screen icon")
    home_page.is_element_displayed(live_page.crop_icon)
    logger.info(f"✅Found crop icon")

    # commented for future use
    # home_page.is_element_displayed(home_page.back_video_icon)
    # logger.info(f"✅Found back video icon")
    # home_page.is_element_displayed(home_page.forward_video_icon)
    # logger.info(f"✅Found forward video icon")

    # Validate play/pause functionality of the video
    # home_page.wait_until_visible_with_retry(home_page.play_pause_button,3)
    # home_page.click_element(home_page.play_pause_button)
    # logger.info(f"⏸️ Paused the video")
    # home_page.wait_until_invisible_with_retry(home_page.play_pause_button,5)
    # # home_page.wait_and_click_element(home_page.live_views_element)
    # home_page.click_live_views_until_comment_field_disappears(3)
    # home_page.wait_until_visible_with_retry(home_page.play_pause_button,3)
    # home_page.click_element(home_page.play_pause_button)
    # logger.info(f"⏸️ play the video")
    # home_page.wait_until_invisible_with_retry(home_page.play_pause_button, 5)
    # home_page.back_from_video_with_retry(10)
    # home_page.wait_for_content_to_load()


    # commented for future use
    # Scroll down and open another livestream video
    # home_page.wait_for_content_to_load()
    # home_page.swipe_up(start_y=0.7,end_y=0.2)
    # home_page.wait_and_click_element(home_page.more_livestream_videos)
    # home_page.wait_until_visible_with_retry(home_page.live_views_element, 20)
    # home_page.click_element(home_page.live_views_element)
    #
    # # Validate essential icons and play/pause functionality for second livestream
    # home_page.is_element_displayed(home_page.comment_icon)
    # home_page.is_element_displayed(home_page.full_screen_icon)
    # home_page.is_element_displayed(home_page.crop_icon)
    # home_page.is_element_displayed(home_page.back_video_icon)
    # home_page.is_element_displayed(home_page.forward_video_icon)
    # home_page.wait_until_visible_with_retry(home_page.play_pause_button, 3)
    # home_page.click_element(home_page.play_pause_button)
    # home_page.wait_until_invisible_with_retry(home_page.play_pause_button, 5)
    # home_page.wait_and_click_element(home_page.live_views_element)
    # home_page.wait_until_visible_with_retry(home_page.play_pause_button, 3)
    # home_page.click_element(home_page.play_pause_button)
    # home_page.wait_until_invisible_with_retry(home_page.play_pause_button, 5)
    # home_page.back_from_video_with_retry(10)
    # home_page.swipe_down(end_y=0.8)
    # home_page.wait_and_click_element(home_page.go_back)
    # home_page.wait_and_click_element(home_page.home_button)