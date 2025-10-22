import time
import pytest

from tests.mobile_app.pages.about_page import AboutPage
from tests.mobile_app.pages.base_page import BasePage
from tests.mobile_app.pages.help_and_feedback import HelpFeedback
from tests.mobile_app.pages.dark_mode import DarkMode
from tests.mobile_app.pages.side_bar_menu_page import SideBarMenu
from tests.mobile_app.utils.attempts import Attempts
from tests.mobile_app.utils.constants import DARK_MODE, ABOUT, DOWNLOADS, \
    HELP_FEEDBACK_HEADING, HELP_CENTER_TEXT, \
    FEEDBACK_TEXT, NEED_HELP_TEXT, REPORT_BUG_TEXT, SUGGEST_IMPROVEMENT_TEXT, ASK_QUESTION_TEXT, CANCEL_TEXT, \
    TERMS_OF_USE_TEXT, PRIVACY_POLICY_TEXT, DARK_MODE_HEADING, \
    DEVICE_SETTING, GETTR_TERMS_OF_USE_HEADING, GETTR_PRIVACY_POLICY_HEADING
from tests.mobile_app.utils.messages import VALUE_MISTACH_ERROR
from tests.mobile_app.utils.timers import TimeOut


@pytest.mark.post_login
@pytest.mark.stage_1
@pytest.mark.requires_login
def test_validates_sidebar_downloads_help_and_feedback_about_tab_contents(app_driver, logger, platform):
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
    side_bar_menu_page.is_element_displayed(side_bar_menu_page.downloads_tab)
    side_bar_menu_page.is_element_displayed(side_bar_menu_page.help_feedback_tab)
    side_bar_menu_page.is_element_displayed(side_bar_menu_page.about_tab)
    side_bar_menu_page.click_element(side_bar_menu_page.downloads_tab)

    # Validate Downloads tab
    side_bar_menu_page.wait_until_visible_with_retry(side_bar_menu_page.downloads_tab,Attempts.THREE,TimeOut.TWO_SECONDS)
    downloads_heading = side_bar_menu_page.get_element_text_cross_platform(side_bar_menu_page.downloads_tab, platform)
    assert downloads_heading == DOWNLOADS, VALUE_MISTACH_ERROR
    side_bar_menu_page.click_element(side_bar_menu_page.go_back)

    # Validate Help & Feedback tab
    side_bar_menu_page.is_element_displayed(side_bar_menu_page.profile_icon)
    side_bar_menu_page.click_element(side_bar_menu_page.profile_icon)
    side_bar_menu_page.is_element_displayed(side_bar_menu_page.downloads_tab)
    side_bar_menu_page.is_element_displayed(side_bar_menu_page.help_feedback_tab)
    side_bar_menu_page.click_element(side_bar_menu_page.help_feedback_tab)

    help_and_feedback_page = HelpFeedback()
    help_and_feedback_page.wait_until_visible_with_retry(help_and_feedback_page.help_feedback_heading,Attempts.THREE,TimeOut.TWO_SECONDS)
    help_and_feedback_page.is_element_displayed(help_and_feedback_page.help_feedback_heading)
    help_and_feedback_heading = help_and_feedback_page.get_element_text_cross_platform(
        help_and_feedback_page.help_feedback_heading, platform)
    assert help_and_feedback_heading == HELP_FEEDBACK_HEADING

    # Verify Help & Feedback sub-options
    help_and_feedback_page.is_element_displayed(help_and_feedback_page.help_center)
    help_and_feedback_page.is_element_displayed(help_and_feedback_page.feedback)
    help_center_text = help_and_feedback_page.get_element_text_cross_platform(help_and_feedback_page.help_center, platform)
    feedback_text = help_and_feedback_page.get_element_text_cross_platform(help_and_feedback_page.feedback, platform)
    assert help_center_text == HELP_CENTER_TEXT, VALUE_MISTACH_ERROR
    assert feedback_text == FEEDBACK_TEXT, VALUE_MISTACH_ERROR

    # Validate Feedback flow (Need Help options)
    help_and_feedback_page.click_element(help_and_feedback_page.feedback)
    help_and_feedback_page.wait_until_visible_with_retry(help_and_feedback_page.need_help, Attempts.THREE,TimeOut.THREE_SECONDS)

    help_and_feedback_page.is_element_displayed(help_and_feedback_page.report_bug)
    help_and_feedback_page.is_element_displayed(help_and_feedback_page.suggest_improvement)
    help_and_feedback_page.is_element_displayed(help_and_feedback_page.ask_question)
    help_and_feedback_page.is_element_displayed(help_and_feedback_page.cancel_button)
    need_help_text = help_and_feedback_page.get_element_text(help_and_feedback_page.need_help)
    report_bug_text = help_and_feedback_page.get_element_text(help_and_feedback_page.report_bug)
    suggest_improvement_text = help_and_feedback_page.get_element_text(help_and_feedback_page.suggest_improvement)
    ask_question_text = help_and_feedback_page.get_element_text(help_and_feedback_page.ask_question)
    cancel_button_text = help_and_feedback_page.get_element_text(help_and_feedback_page.cancel_button)
    if platform == "ios":
        assert need_help_text == NEED_HELP_TEXT, VALUE_MISTACH_ERROR
    assert report_bug_text == REPORT_BUG_TEXT, VALUE_MISTACH_ERROR
    assert suggest_improvement_text == SUGGEST_IMPROVEMENT_TEXT, VALUE_MISTACH_ERROR
    assert ask_question_text == ASK_QUESTION_TEXT, VALUE_MISTACH_ERROR
    assert cancel_button_text == CANCEL_TEXT, VALUE_MISTACH_ERROR

    help_and_feedback_page.click_element(help_and_feedback_page.cancel_button)
    help_and_feedback_page.click_element(help_and_feedback_page.go_back)

    side_bar_menu_page.is_element_displayed(side_bar_menu_page.profile_icon)
    side_bar_menu_page.click_element(side_bar_menu_page.profile_icon)
    side_bar_menu_page.is_element_displayed(side_bar_menu_page.downloads_tab)
    side_bar_menu_page.is_element_displayed(side_bar_menu_page.about_tab)
    side_bar_menu_page.click_element(side_bar_menu_page.about_tab)

    # Validate About tab
    about_page = AboutPage()
    about_page.wait_until_visible_with_retry(side_bar_menu_page.about_tab, Attempts.THREE,TimeOut.TWO_SECONDS)
    about_heading = help_and_feedback_page.get_element_text_cross_platform(side_bar_menu_page.about_tab, platform)
    assert about_heading == ABOUT

    # Verify About tab elements are displayed
    about_page.is_element_displayed(about_page.app_version)
    about_page.is_element_displayed(about_page.terms_of_use)
    about_page.is_element_displayed(about_page.privacy_policy)

    app_version_text = about_page.get_element_text_cross_platform(about_page.app_version, platform)
    terms_of_use_text = about_page.get_element_text_cross_platform(about_page.terms_of_use, platform)
    privacy_policy_text = about_page.get_element_text_cross_platform(about_page.privacy_policy, platform)

    assert "Version" in app_version_text, VALUE_MISTACH_ERROR
    assert terms_of_use_text == TERMS_OF_USE_TEXT, VALUE_MISTACH_ERROR
    assert privacy_policy_text == PRIVACY_POLICY_TEXT, VALUE_MISTACH_ERROR

    # --- Step 2: Validate Terms of Use and Privacy Policy flows (iOS only as no locator present for android)
    about_page.verify_terms_and_privacy(platform, GETTR_TERMS_OF_USE_HEADING, GETTR_PRIVACY_POLICY_HEADING)
    about_page.click_element(about_page.go_back)

    side_bar_menu_page.is_element_displayed(side_bar_menu_page.profile_icon)
    side_bar_menu_page.click_element(side_bar_menu_page.profile_icon)
    side_bar_menu_page.is_element_displayed(side_bar_menu_page.about_tab)
    side_bar_menu_page.is_element_displayed(side_bar_menu_page.dark_mode_tab)
    side_bar_menu_page.click_element(side_bar_menu_page.dark_mode_tab)

    # Validate Dark Mode tab
    dark_mode_page = DarkMode()
    dark_mode_page.wait_until_visible_with_retry(dark_mode_page.dark_mode_heading, Attempts.THREE,TimeOut.TWO_SECONDS)
    dark_mode_heading = dark_mode_page.get_element_text_cross_platform(dark_mode_page.dark_mode_heading, platform)
    assert DARK_MODE_HEADING in dark_mode_heading

    # # Verify Dark Mode elements
    dark_mode_page.is_element_displayed(dark_mode_page.dark_mode)
    dark_mode_page.is_element_displayed(dark_mode_page.use_device_setting)
    dark_mode_text = dark_mode_page.get_element_text_cross_platform(dark_mode_page.dark_mode, platform)
    device_setting_text = dark_mode_page.get_element_text_cross_platform(dark_mode_page.use_device_setting, platform)
    assert dark_mode_text == DARK_MODE, VALUE_MISTACH_ERROR
    assert device_setting_text == DEVICE_SETTING, VALUE_MISTACH_ERROR

    # Toggle Dark Mode ON/OFF
    dark_mode_page.click_element(dark_mode_page.dark_mode_toggle)
    dark_mode_page.wait_for_content_to_load()
    dark_mode_page.click_element(dark_mode_page.dark_mode_toggle)
    time.sleep(1)
    dark_mode_page.wait_and_click_element(dark_mode_page.home_button)