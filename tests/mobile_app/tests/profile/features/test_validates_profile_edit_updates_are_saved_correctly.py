import os
import pytest
from tests.mobile_app.pages.base_page import BasePage
from tests.mobile_app.pages.profile_page import ProfilePage
from tests.mobile_app.pages.side_bar_menu_page import SideBarMenu
from tests.mobile_app.utils.attempts import Attempts
from tests.mobile_app.utils.constants import NEW_USERNAME, WEBSITE, LOCATION, BIO, ALEX_USERNAME
from tests.mobile_app.utils.messages import VALUE_MISTACH_ERROR
from tests.mobile_app.utils.timers import TimeOut


@pytest.mark.core
@pytest.mark.post_login
@pytest.mark.stage_1
@pytest.mark.requires_login
def test_validates_edit_profile_details_updated(app_driver, logger, platform):
    
    driver = app_driver["driver"]
    platform = app_driver["platform"]
    logger = app_driver["logger"]
    BasePage.init_base(driver, logger, platform)

    # Validate sidebar menu elements
    side_bar_menu_page = SideBarMenu()
    side_bar_menu_page.wait_until_visible_with_retry(side_bar_menu_page.home_button, Attempts.THREE,TimeOut.THREE_SECONDS)
    side_bar_menu_page.wait_and_click_element(side_bar_menu_page.home_button)
    side_bar_menu_page.is_element_displayed(side_bar_menu_page.profile_icon)
    side_bar_menu_page.click_element(side_bar_menu_page.profile_icon)
    side_bar_menu_page.is_element_displayed(side_bar_menu_page.profile_tab)
    side_bar_menu_page.is_element_displayed(side_bar_menu_page.messages_tab)
    side_bar_menu_page.click_element(side_bar_menu_page.profile_tab)

    # Navigate to Profile
    profile_page = ProfilePage()
    profile_page.wait_until_visible_with_retry(profile_page.edit_profile,Attempts.THREE,TimeOut.THREE_SECONDS)
    profile_page.is_element_displayed(profile_page.search_in_user_profile_icon)
    profile_page.is_element_displayed(profile_page.share_user_profile_icon)
    profile_page.is_element_displayed(profile_page.edit_profile)

    # Store existing values
    username_text = profile_page.get_element_text_cross_platform(
        profile_page.profile_info_texts_by_index(2), platform
    )
    location_text = profile_page.get_element_text_cross_platform(
        profile_page.profile_info_texts_by_index(6), platform
    )
    website_text = profile_page.get_element_text_cross_platform(
        profile_page.profile_info_texts_by_index(8), platform
    )
    bio_text = profile_page.get_element_text_cross_platform(
        profile_page.profile_info_texts_by_index(9), platform
    )

    # Update profile with new values
    profile_page.click_element(profile_page.edit_profile)
    username = os.getenv("USERNAME")
    if "alex" in username:
        profile_page.clear_and_set_text(profile_page.profile_input_fields_by_index(1),ALEX_USERNAME)
    else:
        profile_page.clear_and_set_text(profile_page.profile_input_fields_by_index(1),NEW_USERNAME)
    profile_page.clear_and_set_text(profile_page.profile_input_fields_by_index(2),BIO)
    profile_page.clear_and_set_text(profile_page.profile_input_fields_by_index(3),LOCATION)
    profile_page.clear_and_set_text(profile_page.profile_input_fields_by_index(4),WEBSITE)
    profile_page.click_element(profile_page.save_profile)
    profile_page.wait_until_visible_with_retry(profile_page.profile_saved,Attempts.FIVE,TimeOut.TWO_SECONDS)
    profile_page.wait_for_content_to_load(TimeOut.TWO_SECONDS)


    # Verify updated values are displayed on profile
    new_username_text = profile_page.get_element_text_cross_platform(
        profile_page.profile_info_texts_by_index(2), platform
    )
    new_location_text = profile_page.get_element_text_cross_platform(
        profile_page.profile_info_texts_by_index(6), platform
    )
    new_website_text = profile_page.get_element_text_cross_platform(
        profile_page.profile_info_texts_by_index(8), platform
    )
    new_bio_text = profile_page.get_element_text_cross_platform(
        profile_page.profile_info_texts_by_index(9), platform
    )
    username = os.getenv("USERNAME")
    if "alex" in username:
        assert new_username_text == ALEX_USERNAME, VALUE_MISTACH_ERROR
    else:
        assert new_username_text == NEW_USERNAME, VALUE_MISTACH_ERROR
    assert new_bio_text == BIO, VALUE_MISTACH_ERROR
    assert new_location_text == LOCATION, VALUE_MISTACH_ERROR
    assert new_website_text == WEBSITE, VALUE_MISTACH_ERROR

    # Revert changes back to original values
    profile_page.click_element(profile_page.edit_profile)
    profile_page.clear_and_set_text(profile_page.profile_input_fields_by_index(1), username_text)
    profile_page.clear_and_set_text(profile_page.profile_input_fields_by_index(2), bio_text)
    profile_page.clear_and_set_text(profile_page.profile_input_fields_by_index(3), location_text)
    profile_page.clear_and_set_text(profile_page.profile_input_fields_by_index(4), website_text)
    profile_page.click_element(profile_page.save_profile)
    profile_page.wait_until_visible_with_retry(profile_page.profile_saved,Attempts.FIVE,TimeOut.TWO_SECONDS)
    profile_page.wait_for_content_to_load(TimeOut.TWO_SECONDS)

    # ✅ Verify old values are restored
    restored_username_text = profile_page.get_element_text_cross_platform(
        profile_page.profile_info_texts_by_index(2), platform
    )
    restored_location_text = profile_page.get_element_text_cross_platform(
        profile_page.profile_info_texts_by_index(6), platform
    )
    restored_website_text = profile_page.get_element_text_cross_platform(
        profile_page.profile_info_texts_by_index(8), platform
    )
    restored_bio_text = profile_page.get_element_text_cross_platform(
        profile_page.profile_info_texts_by_index(9), platform
    )

    assert restored_username_text == username_text, VALUE_MISTACH_ERROR
    assert restored_bio_text == bio_text, VALUE_MISTACH_ERROR
    assert restored_location_text == location_text, VALUE_MISTACH_ERROR
    assert restored_website_text == website_text, VALUE_MISTACH_ERROR

    profile_page.wait_and_click_element(profile_page.home_button)


