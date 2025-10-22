import pytest

from tests.mobile_app.pages.account_page import AccountPage
from tests.mobile_app.pages.base_page import BasePage
from tests.mobile_app.pages.notifications_page import Notifications
from tests.mobile_app.pages.settings import Settings
from tests.mobile_app.pages.side_bar_menu_page import SideBarMenu
from tests.mobile_app.utils.attempts import Attempts
from tests.mobile_app.utils.constants import SETTINGS_HEADING, ACCOUNT_TAB, CONTENT_PRIVACY_TAB, \
    SECURITY_ACCOUNT_ACCESS_TAB, NOTIFICATIONS_TAB, DISPLAY_LANGUAGES_TAB, ACCOUNT_INFORMATION_TEXT, \
    DELETE_ACCOUNT_TEXT, CHANGE_PASSWORD_TEXT, USERNAME, PASSWORD, PHONE, EMAIL, VERIFY_ACCOUNT_HEADING, \
    CHANGE_PASSWORD_DETAILS, USE_PASSWORD, SEND_CODE_VIA_EMAIL_TEXT, DELETE_ACCOUNT_HEADING, DELETE_ACCOUNT_DESCRIPTION, \
    CONTENT_PRIVACY_HEADING, MUTED_BLOCKED_TEXT, DIRECT_MESSAGES_TEXT, GTOK, ALLOW_MESSAGES_FROM, PEOPLE_YOU_FOLLOW, \
    VERIFIED_ACCOUNTS, MANAGE_WHO_CAN_MESSAGE_YOU, MUTED_TEXT ,BLOCKED_TEXT , EVERYONE
from tests.mobile_app.utils.messages import VALUE_MISTACH_ERROR
from tests.mobile_app.utils.timers import TimeOut


@pytest.mark.post_login
@pytest.mark.stage_1
@pytest.mark.requires_login
def test_validates_settings_accounts_tab_options(app_driver, logger, platform):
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
    side_bar_menu_page.is_element_displayed(side_bar_menu_page.analytics_tab)
    side_bar_menu_page.click_element(side_bar_menu_page.settings_tab)
    settings_page = Settings()

    # --- Step 1: Validate Settings Heading ---
    logger.info("🔎 Checking if Settings heading is displayed")
    settings_page.is_element_displayed(settings_page.settings_heading)
    settings_heading = settings_page.get_element_text_cross_platform(settings_page.settings_heading, platform)
    logger.info(f"✅ Settings heading found: {settings_heading}")
    assert SETTINGS_HEADING in settings_heading, VALUE_MISTACH_ERROR

    # --- Step 2: Validate All Settings Tabs are Displayed ---
    logger.info("🔎 Validating Settings tabs are displayed")
    settings_page.is_element_displayed(settings_page.account_tab)
    settings_page.is_element_displayed(settings_page.content_privacy_tab)
    settings_page.is_element_displayed(settings_page.security_and_account_access_tab)
    settings_page.is_element_displayed(settings_page.notification_tab)
    settings_page.is_element_displayed(settings_page.display_languages_tab)

    # --- Step 3: Get Text for All Tabs ---
    account_tab_text = settings_page.get_element_text_cross_platform(settings_page.account_tab, platform)
    content_privacy_tab_text = settings_page.get_element_text_cross_platform(settings_page.content_privacy_tab,
                                                                             platform)
    security_account_tab_text = settings_page.get_element_text_cross_platform(
        settings_page.security_and_account_access_tab, platform)
    notification_tab_text = settings_page.get_element_text_cross_platform(settings_page.notification_tab, platform)
    display_languages_tab_text = settings_page.get_element_text_cross_platform(settings_page.display_languages_tab,
                                                                               platform)
    logger.info(f"✅ Tabs found: {account_tab_text}, {content_privacy_tab_text}, {security_account_tab_text}, {notification_tab_text}, {display_languages_tab_text}")

    # --- Step 4: Assertions for Tab Headings ---
    assert ACCOUNT_TAB in account_tab_text, VALUE_MISTACH_ERROR
    assert CONTENT_PRIVACY_TAB in content_privacy_tab_text, VALUE_MISTACH_ERROR
    assert SECURITY_ACCOUNT_ACCESS_TAB in security_account_tab_text, VALUE_MISTACH_ERROR
    assert NOTIFICATIONS_TAB in notification_tab_text, VALUE_MISTACH_ERROR
    assert DISPLAY_LANGUAGES_TAB in display_languages_tab_text, VALUE_MISTACH_ERROR
    logger.info("✅ All settings tab headings verified successfully")

    settings_page.click_element(settings_page.account_tab)
    accounts_page = AccountPage()

    # --- Step 1: Validate Account Section Tabs are Displayed ---
    logger.info("🔎 Validating Account section tabs are displayed")
    accounts_page.wait_until_visible_with_retry(accounts_page.account_information_tab, Attempts.THREE,TimeOut.THREE_SECONDS)
    accounts_page.is_element_displayed(accounts_page.account_information_tab)
    accounts_page.is_element_displayed(accounts_page.delete_account_tab)
    accounts_page.is_element_displayed(accounts_page.change_password_tab)

    # --- Step 2: Get Text for Account Section Tabs ---
    account_information_text = accounts_page.get_element_text_cross_platform(accounts_page.account_information_tab,platform)
    delete_account_text = accounts_page.get_element_text_cross_platform(accounts_page.delete_account_tab, platform)
    change_password_text = accounts_page.get_element_text_cross_platform(accounts_page.change_password_tab, platform)
    logger.info(f"✅ Account section tabs found: {account_information_text}, {delete_account_text}, {change_password_text}")

    # --- Step 3: Assertions for Tab Headings ---
    assert ACCOUNT_INFORMATION_TEXT in account_information_text, VALUE_MISTACH_ERROR
    assert DELETE_ACCOUNT_TEXT in delete_account_text, VALUE_MISTACH_ERROR
    assert CHANGE_PASSWORD_TEXT in change_password_text, VALUE_MISTACH_ERROR
    logger.info("✅ Account section tab headings verified successfully")

    accounts_page.click_element(accounts_page.account_information_tab)
    accounts_page.wait_until_visible_with_retry(accounts_page.log_out,Attempts.THREE,TimeOut.THREE_SECONDS)

    # --- Username Tab ---
    logger.info("🔎 Validating Username tab")
    assert accounts_page.is_element_displayed(accounts_page.username_tab)
    username_text = accounts_page.get_element_text_cross_platform(accounts_page.username_tab, platform)
    assert USERNAME in username_text, VALUE_MISTACH_ERROR
    logger.info(f"✅ Username tab verified: {username_text}")

    # --- Password Tab ---
    logger.info("🔎 Validating Password tab")
    assert accounts_page.is_element_displayed(accounts_page.password_tab)
    password_text = accounts_page.get_element_text_cross_platform(accounts_page.password_tab, platform)
    assert PASSWORD in password_text, VALUE_MISTACH_ERROR
    logger.info(f"✅ Password tab verified: {password_text}")

    # --- Phone Tab ---
    logger.info("🔎 Validating Phone tab")
    assert accounts_page.is_element_displayed(accounts_page.phone_tab)
    phone_text = accounts_page.get_element_text_cross_platform(accounts_page.phone_tab, platform)
    assert PHONE in phone_text, VALUE_MISTACH_ERROR
    logger.info(f"✅ Phone tab verified: {phone_text}")

    # --- Email Tab ---
    logger.info("🔎 Validating Email tab")
    assert accounts_page.is_element_displayed(accounts_page.email_tab)
    email_text = accounts_page.get_element_text_cross_platform(accounts_page.email_tab, platform)
    assert EMAIL in email_text, VALUE_MISTACH_ERROR
    logger.info(f"✅ Email tab verified: {email_text}")

    accounts_page.is_element_displayed(accounts_page.log_out)
    accounts_page.click_element(accounts_page.go_back)

    accounts_page.wait_and_click_element(accounts_page.change_password_tab)
    accounts_page.wait_until_visible_with_retry(accounts_page.use_password, Attempts.THREE,TimeOut.THREE_SECONDS)

    # --- Verify elements are displayed and capture their texts ---
    logger.info("🔎 Validating Change Password flow elements")
    assert accounts_page.is_element_displayed(accounts_page.verify_account_heading)
    verify_account_heading_text = accounts_page.get_element_text_cross_platform(accounts_page.verify_account_heading,
                                                                                platform)

    assert accounts_page.is_element_displayed(accounts_page.change_password_text)
    change_password_text = accounts_page.get_element_text_cross_platform(accounts_page.change_password_text, platform)

    assert accounts_page.is_element_displayed(accounts_page.use_password)
    use_password_text = accounts_page.get_element_text_cross_platform(accounts_page.use_password, platform)

    send_code_text = accounts_page.get_element_text_cross_platform(accounts_page.send_code_via_email, platform)

    # --- Perform all assertions together ---
    assert verify_account_heading_text == VERIFY_ACCOUNT_HEADING, VALUE_MISTACH_ERROR
    assert change_password_text == CHANGE_PASSWORD_DETAILS, VALUE_MISTACH_ERROR
    assert use_password_text == USE_PASSWORD, VALUE_MISTACH_ERROR
    assert SEND_CODE_VIA_EMAIL_TEXT in send_code_text, VALUE_MISTACH_ERROR
    logger.info("✅ Change Password flow verified successfully")
    accounts_page.click_element(accounts_page.go_back)

    # --- Delete Account Section ---
    logger.info("🔎 Navigating to Delete Account tab")
    accounts_page.wait_and_click_element(accounts_page.delete_account_tab)
    accounts_page.wait_until_visible_with_retry(accounts_page.delete_account, Attempts.THREE,TimeOut.THREE_SECONDS)

    logger.info("🔎 Validating Delete Account heading and description")
    accounts_page.is_element_displayed(accounts_page.delete_account_heading)
    delete_account_heading_text = accounts_page.get_element_text_cross_platform(accounts_page.delete_account_heading,
                                                                                platform)

    accounts_page.is_element_displayed(accounts_page.delete_account_description)
    delete_account_description_text = accounts_page.get_element_text_cross_platform(
        accounts_page.delete_account_description, platform)

    assert delete_account_heading_text == DELETE_ACCOUNT_HEADING, VALUE_MISTACH_ERROR
    assert delete_account_description_text == DELETE_ACCOUNT_DESCRIPTION, VALUE_MISTACH_ERROR
    logger.info(f"✅ Delete Account verified: {delete_account_heading_text}, {delete_account_description_text}")

    accounts_page.click_element(accounts_page.go_back)
    accounts_page.wait_and_click_element(accounts_page.go_back)

    # --- Content Privacy Section ---
    logger.info("🔎 Navigating to Content Privacy tab")
    accounts_page.wait_and_click_element(accounts_page.content_privacy_tab)
    accounts_page.wait_until_visible_with_retry(accounts_page.gtok_tab, Attempts.THREE,TimeOut.THREE_SECONDS)

    logger.info("🔎 Validating Content Privacy tabs")
    accounts_page.is_element_displayed(accounts_page.content_privacy_heading)
    accounts_page.is_element_displayed(accounts_page.muted_blocked_tab)
    accounts_page.is_element_displayed(accounts_page.direct_messages_tab)
    accounts_page.is_element_displayed(accounts_page.gtok_tab)

    content_privacy_text = accounts_page.get_element_text_cross_platform(accounts_page.content_privacy_heading, platform)
    muted_blocked_text = accounts_page.get_element_text_cross_platform(accounts_page.muted_blocked_tab, platform)
    direct_messages_text = accounts_page.get_element_text_cross_platform(accounts_page.direct_messages_tab, platform)
    gtok_text = accounts_page.get_element_text_cross_platform(accounts_page.gtok_tab, platform)

    assert CONTENT_PRIVACY_HEADING in content_privacy_text, VALUE_MISTACH_ERROR
    assert MUTED_BLOCKED_TEXT in muted_blocked_text, VALUE_MISTACH_ERROR
    assert DIRECT_MESSAGES_TEXT in direct_messages_text, VALUE_MISTACH_ERROR
    assert gtok_text == GTOK, VALUE_MISTACH_ERROR
    logger.info(
        f"✅ Content Privacy verified: {content_privacy_text}, {muted_blocked_text}, {direct_messages_text}, {gtok_text}")

    # --- Muted/Blocked Section ---
    logger.info("🔎 Navigating to Muted and Blocked tab")
    accounts_page.click_element(accounts_page.muted_blocked_tab)
    accounts_page.wait_until_visible_with_retry(accounts_page.muted_tab, Attempts.TWO,TimeOut.THREE_SECONDS)

    assert accounts_page.is_element_displayed(accounts_page.muted_tab)
    muted_text = accounts_page.get_element_text_cross_platform(accounts_page.muted_tab, platform)
    assert MUTED_TEXT in muted_text, VALUE_MISTACH_ERROR
    logger.info(f"✅ Muted tab verified: {muted_text}")

    assert accounts_page.is_element_displayed(accounts_page.blocked_tab)
    blocked_text = accounts_page.get_element_text_cross_platform(accounts_page.blocked_tab, platform)
    assert BLOCKED_TEXT in blocked_text, VALUE_MISTACH_ERROR
    logger.info(f"✅ Blocked tab verified: {blocked_text}")

    accounts_page.click_element(accounts_page.go_back)

    # --- Direct Messages Section ---
    logger.info("🔎 Navigating to Direct Messages tab")
    accounts_page.wait_and_click_element(accounts_page.direct_messages_tab)
    accounts_page.wait_until_visible_with_retry(accounts_page.direct_messages_privacy, Attempts.THREE,TimeOut.THREE_SECONDS)

    logger.info("🔎 Validating Direct Messages privacy options")
    assert accounts_page.is_element_displayed(accounts_page.allow_messages_from)
    allow_messages_from_text = accounts_page.get_element_text_cross_platform(accounts_page.allow_messages_from,platform)

    assert accounts_page.is_element_displayed(accounts_page.people_you_follow)
    people_you_follow_text = accounts_page.get_element_text_cross_platform(accounts_page.people_you_follow, platform)

    assert accounts_page.is_element_displayed(accounts_page.verified_accounts)
    verified_accounts_text = accounts_page.get_element_text_cross_platform(accounts_page.verified_accounts, platform)

    assert accounts_page.is_element_displayed(accounts_page.from_everyone)
    from_everyone_text = accounts_page.get_element_text_cross_platform(accounts_page.from_everyone, platform)

    assert accounts_page.is_element_displayed(accounts_page.manage_who_can_message_you)
    manage_who_can_message_you_text = accounts_page.get_element_text_cross_platform(
        accounts_page.manage_who_can_message_you, platform)

    assert allow_messages_from_text == ALLOW_MESSAGES_FROM, VALUE_MISTACH_ERROR
    assert people_you_follow_text == PEOPLE_YOU_FOLLOW, VALUE_MISTACH_ERROR
    assert verified_accounts_text == VERIFIED_ACCOUNTS, VALUE_MISTACH_ERROR
    assert from_everyone_text == EVERYONE, VALUE_MISTACH_ERROR
    assert manage_who_can_message_you_text == MANAGE_WHO_CAN_MESSAGE_YOU, VALUE_MISTACH_ERROR
    logger.info(f"✅ Direct Messages verified: {allow_messages_from_text}, {people_you_follow_text}, {verified_accounts_text}, {from_everyone_text}, {manage_who_can_message_you_text}")
    accounts_page.click_element(accounts_page.go_back)
    accounts_page.wait_and_click_element(accounts_page.go_back)

    # --- Notifications Section ---
    logger.info("🔎 Navigating to Notification settings")
    # commented due to changed flow will update it later accordingly
    accounts_page.wait_and_click_element(accounts_page.notification_tab)

    notification_page = Notifications()
    notification_page.wait_until_visible_with_retry(notification_page.manage_notification, Attempts.THREE,TimeOut.THREE_SECONDS)

    logger.info("🔎 Verifying Notification toggles are displayed")
    notification_page.is_element_displayed(notification_page.manage_notification)
    notification_page.is_element_displayed(notification_page.likes_toggle)
    notification_page.is_element_displayed(notification_page.reposts_and_quotes_toggle)
    notification_page.is_element_displayed(notification_page.replies_toggle)
    notification_page.is_element_displayed(notification_page.mentions_toggle)
    notification_page.is_element_displayed(notification_page.new_followers_toggle)
    notification_page.is_element_displayed(notification_page.direct_messages_toggle)
    logger.info("✅ Notification toggles verified successfully")

    notification_page.wait_and_click_element(notification_page.go_back)

    # --- Display & Languages Section ---
    logger.info("🔎 Navigating to Display and Languages settings")
    accounts_page.wait_and_click_element(accounts_page.display_languages_tab)
    accounts_page.wait_until_visible_with_retry(accounts_page.languages_tab,Attempts.THREE,TimeOut.THREE_SECONDS)

    accounts_page.is_element_displayed(accounts_page.media_quality_tab)
    accounts_page.is_element_displayed(accounts_page.display_tab)
    accounts_page.is_element_displayed(accounts_page.languages_tab)
    logger.info("✅ Display and Languages tabs verified")

    accounts_page.click_element(accounts_page.media_quality_tab)

    logger.info("🔎 Validating Media Quality options")
    accounts_page.is_element_displayed(accounts_page.media_storage_tab)
    accounts_page.is_element_displayed(accounts_page.high_quality_media_tab)
    accounts_page.is_element_displayed(accounts_page.video_autoplay_tab)
    logger.info("✅ Media Quality settings verified")

    accounts_page.wait_and_click_element(accounts_page.home_button)
    logger.info("🏠 Returned to Home successfully")



































