import pytest
from selenium.common import TimeoutException
from tests.mobile_app.pages.base_page import BasePage
from tests.mobile_app.pages.messages_page import Messages
from tests.mobile_app.pages.analytics_page import Analytics
from tests.mobile_app.pages.bookmarks_page import BookMarks
from tests.mobile_app.pages.side_bar_menu_page import SideBarMenu
from tests.mobile_app.utils.attempts import Attempts
from tests.mobile_app.utils.constants import DIRECT_MESSAGES, NEW_CHAT_HEADING, CREATE_GROUP, \
    BOOKMARKS_HEADING, NO_BOOKMARKS, ANALYTICS_HEADING, DATA_UPDATED_HEADING, OVERVIEW_HEADING, NEW_FOLLOWERS_HEADING, \
    IMPRESSIONS_HEADING, MENTIONS_HEADING, PROFILE_VIEWS_HEADING, POSTS_HEADING, \
    TIME_RANGE_HEADING, LAST_7_DAYS_HEADING, APPLY_BUTTON_HEADING, YESTERDAY_HEADING, \
    LAST_MONTH_HEADING, TOP_POST_HEADING, TOP_GTOK_HEADING, \
    DATA_UNAVAILABLE_HEADING, LAST_MONTH_DATA_UNAVAILABLE_HEADING
from tests.mobile_app.utils.messages import VALUE_MISTACH_ERROR
from tests.mobile_app.utils.timers import TimeOut


@pytest.mark.core
@pytest.mark.post_login
@pytest.mark.stage_1
@pytest.mark.requires_login
def test_validates_sidebar_messages_bookmarks_analytics_content(app_driver, logger, platform):
    driver = app_driver["driver"]
    platform = app_driver["platform"]
    logger = app_driver["logger"]
    BasePage.init_base(driver, logger, platform)
    side_bar_menu_page = SideBarMenu()

    logger.info("🔎 Waiting for sidebar menu to load")
    side_bar_menu_page.wait_until_visible_with_retry(side_bar_menu_page.home_button, Attempts.FIVE,TimeOut.THREE_SECONDS)

    logger.info("🏠 Clicking Home button")
    side_bar_menu_page.wait_and_click_element(side_bar_menu_page.home_button)

    logger.info("👤 Navigating to Profile section")
    side_bar_menu_page.wait_until_visible_with_retry(side_bar_menu_page.profile_icon, Attempts.THREE,TimeOut.THREE_SECONDS)
    side_bar_menu_page.wait_and_click_element(side_bar_menu_page.profile_icon)

    logger.info("🔎 Verifying sidebar menu tabs")
    side_bar_menu_page.is_element_displayed(side_bar_menu_page.profile_tab)
    side_bar_menu_page.is_element_displayed(side_bar_menu_page.messages_tab)
    side_bar_menu_page.is_element_displayed(side_bar_menu_page.bookmarks_tab)
    side_bar_menu_page.is_element_displayed(side_bar_menu_page.analytics_tab)
    logger.info("✅ Sidebar menu tabs verified successfully")

    # --- Messages tab validations ---
    logger.info("✉️ Opening Messages tab")
    side_bar_menu_page.click_element(side_bar_menu_page.messages_tab)
    messages_page = Messages()
    messages_page.wait_until_visible_with_retry(messages_page.direct_messages_heading,Attempts.TWO,TimeOut.THREE_SECONDS)

    logger.info("🔎 Verifying Direct Messages UI elements")
    messages_page.is_element_displayed(messages_page.direct_messages_heading)
    messages_page.is_element_displayed(messages_page.new_chat_icon)
    messages_page.is_element_displayed(messages_page.menu)
    direct_message_heading = messages_page.get_element_text_cross_platform(messages_page.direct_messages_heading, platform)
    assert direct_message_heading == DIRECT_MESSAGES, VALUE_MISTACH_ERROR

    # Validate new chat screen
    logger.info("🆕 Opening New Chat screen")
    messages_page.click_element(messages_page.new_chat_icon)
    messages_page.is_element_displayed(messages_page.new_chat_heading)
    messages_page.is_element_displayed(messages_page.create_group)

    new_chat_heading = messages_page.get_element_text_cross_platform(messages_page.new_chat_heading, platform)
    create_group_text = messages_page.get_element_text_cross_platform(messages_page.create_group, platform)
    assert new_chat_heading == NEW_CHAT_HEADING, VALUE_MISTACH_ERROR
    assert create_group_text == CREATE_GROUP, VALUE_MISTACH_ERROR
    logger.info("✅ New Chat screen verified successfully")

    messages_page.click_element(messages_page.new_chat_go_back)

    logger.info("🔙 Returning to Direct Messages list")
    messages_page.is_element_displayed(messages_page.direct_messages_heading)
    messages_page.is_element_displayed(messages_page.new_chat_icon)
    messages_page.is_element_displayed(messages_page.menu)

    messages_page.click_element(messages_page.go_back)
    logger.info("🏠 Returned from Messages tab successfully")

    # --- Bookmarks tab validations ---
    logger.info("🔎 Verifying Bookmarks tab flow")
    side_bar_menu_page.is_element_displayed(side_bar_menu_page.profile_icon)
    side_bar_menu_page.click_element(side_bar_menu_page.profile_icon)

    logger.info("📑 Clicking Bookmarks tab")
    side_bar_menu_page.is_element_displayed(side_bar_menu_page.bookmarks_tab)
    side_bar_menu_page.click_element(side_bar_menu_page.bookmarks_tab)

    bookmarks_page = BookMarks()
    logger.info("⏳ Waiting for Bookmarks page to load")
    bookmarks_page.wait_until_visible_with_retry(bookmarks_page.bookmarks_heading, Attempts.THREE,TimeOut.THREE_SECONDS)
    bookmarks_page.is_element_displayed(bookmarks_page.bookmarks_heading)
    bookmarks_page.wait_for_content_to_load()

    bookmarks_heading = bookmarks_page.get_element_text_cross_platform(bookmarks_page.bookmarks_heading, platform)
    assert bookmarks_heading == BOOKMARKS_HEADING, VALUE_MISTACH_ERROR
    logger.info("✅ Bookmarks heading verified")

    try:
        logger.info("🔎 Checking if bookmarks posts are present")
        bookmarks_posts = bookmarks_page.wait_until_visible_with_retry(bookmarks_page.bookmarks_posts, Attempts.THREE,TimeOut.THREE_SECONDS)
        if not bookmarks_posts:
            raise TimeoutException
    except TimeoutException:
        logger.info("⚠️ No bookmarks found, verifying empty state")
        bookmarks_page.is_element_displayed(bookmarks_page.no_bookmarks)
        bookmarks_heading = bookmarks_page.get_element_text_cross_platform(bookmarks_page.no_bookmarks, platform)
        assert bookmarks_heading == NO_BOOKMARKS, VALUE_MISTACH_ERROR
        logger.info("✅ No Bookmarks state verified")

    bookmarks_page.click_element(bookmarks_page.go_back)
    logger.info("🔙 Returned from Bookmarks page")

    # --- Analytics tab validations ---
    logger.info("📊 Opening Analytics tab")
    side_bar_menu_page.is_element_displayed(side_bar_menu_page.profile_icon)
    side_bar_menu_page.click_element(side_bar_menu_page.profile_icon)
    side_bar_menu_page.is_element_displayed(side_bar_menu_page.analytics_tab)
    side_bar_menu_page.click_element(side_bar_menu_page.analytics_tab)

    if platform == "android":
        logger.info("📲 Double-clicking Analytics tab on Android due to flow difference")
        side_bar_menu_page.click_element(side_bar_menu_page.analytics_tab)

    analytics_page = Analytics()
    logger.info("⏳ Waiting for Analytics page to load")
    analytics_page.wait_until_visible_with_retry(analytics_page.overview, Attempts.THREE,TimeOut.THREE_SECONDS)
    analytics_page.is_element_displayed(analytics_page.analytics_heading)

    analytic_heading = analytics_page.get_element_text_cross_platform(analytics_page.analytics_heading, platform)
    assert ANALYTICS_HEADING in analytic_heading
    logger.info("✅ Analytics heading verified")

    # Validate Analytics info popup
    logger.info("ℹ️ Opening Analytics info popup")
    analytics_page.click_element(analytics_page.analytics_info)
    analytics_page.is_element_displayed(analytics_page.analytics_data_updated_daily)
    data_update_text = analytics_page.get_element_text_cross_platform(analytics_page.analytics_data_updated_daily, platform)
    assert DATA_UPDATED_HEADING in data_update_text
    logger.info("✅ Analytics info popup verified")
    analytics_page.click_element(analytics_page.ok_button)

    # Verify Overview
    logger.info("📈 Verifying Overview section")
    analytics_page.is_element_displayed(analytics_page.overview)
    overview_text = analytics_page.get_element_text_cross_platform(analytics_page.overview, platform)
    assert OVERVIEW_HEADING in overview_text

    # Verify Impressions
    logger.info("👁️ Verifying Impressions")
    analytics_page.is_element_displayed(analytics_page.impressions)
    impressions_text = analytics_page.get_element_text_cross_platform(analytics_page.impressions, platform)
    assert IMPRESSIONS_HEADING in impressions_text

    # Verify New Followers
    logger.info("👥 Verifying New Followers")
    analytics_page.is_element_displayed(analytics_page.new_followers)
    new_followers_text = analytics_page.get_element_text_cross_platform(analytics_page.new_followers, platform)
    assert NEW_FOLLOWERS_HEADING in new_followers_text

    # Verify Mentions
    logger.info("📢 Verifying Mentions")
    analytics_page.is_element_displayed(analytics_page.mentions)
    mentions_text = analytics_page.get_element_text_cross_platform(analytics_page.mentions, platform)
    assert MENTIONS_HEADING in mentions_text

    # Verify Profile Views
    logger.info("👀 Verifying Profile Views")
    analytics_page.is_element_displayed(analytics_page.profile_views)
    profile_views_text = analytics_page.get_element_text_cross_platform(analytics_page.profile_views, platform)
    assert PROFILE_VIEWS_HEADING in profile_views_text

    # Verify Posts
    logger.info("📝 Verifying Posts")
    analytics_page.is_element_displayed(analytics_page.posts)
    posts_text = analytics_page.get_element_text_cross_platform(analytics_page.posts, platform)
    assert POSTS_HEADING in posts_text

    # Scroll to bottom and validate Top Post
    logger.info("⬇️ Scrolling to validate Top Post")
    analytics_page.scroll_to_bottom(swipes=7)
    analytics_page.wait_until_visible_with_retry(analytics_page.top_post,Attempts.THREE,TimeOut.THREE_SECONDS)
    analytics_page.is_element_displayed(analytics_page.top_post)
    top_post_text = analytics_page.get_element_text_cross_platform(analytics_page.top_post, platform)
    assert TOP_POST_HEADING in top_post_text
    analytics_page.scroll_to_bottom(swipes=2)
    analytics_page.wait_until_visible_with_retry(analytics_page.top_post,Attempts.THREE,TimeOut.THREE_SECONDS)
    analytics_page.is_element_displayed(analytics_page.last_7_days_heading)
    last_days_heading = analytics_page.get_element_text_cross_platform(analytics_page.last_7_days_heading, platform)
    assert LAST_7_DAYS_HEADING in last_days_heading
    logger.info("✅ Last 7 Days heading displayed and verified")

    analytics_page.click_element(analytics_page.last_7_days_heading)
    logger.info("👉 Opened time range filter")

    # Verify available time range options
    analytics_page.is_element_displayed(analytics_page.time_range_heading)
    analytics_page.is_element_displayed(analytics_page.apply_button)
    analytics_page.is_element_displayed(analytics_page.yesterday_heading)
    analytics_page.is_element_displayed(analytics_page.this_month_heading)
    analytics_page.is_element_displayed(analytics_page.last_month_heading)
    analytics_page.is_element_displayed(analytics_page.last_30_days_heading)
    analytics_page.is_element_displayed(analytics_page.custom_heading)
    logger.info("✅ All expected time range options displayed")

    # Yesterday analytics validation
    analytics_page.click_element(analytics_page.yesterday_heading)
    analytics_page.click_element(analytics_page.apply_button)
    analytics_page.wait_for_content_to_load()
    logger.info("📊 Applied Yesterday filter")
    analytics_page.wait_until_visible_with_retry(analytics_page.yesterday_heading, Attempts.THREE,TimeOut.THREE_SECONDS)
    analytics_page.is_element_displayed(analytics_page.yesterday_heading)
    yesterday_text = analytics_page.get_element_text_cross_platform(analytics_page.yesterday_heading, platform)
    assert YESTERDAY_HEADING in yesterday_text
    try:
        data_unavailable = analytics_page.wait_until_visible_with_retry(analytics_page.yesterday_data_unavailable, Attempts.THREE,TimeOut.TWO_SECONDS)
        if data_unavailable:
            data_unavailable_text = analytics_page.get_element_text_cross_platform(
                analytics_page.yesterday_data_unavailable, platform)
            assert DATA_UNAVAILABLE_HEADING in data_unavailable_text
    except TimeoutException:
        analytics_page.wait_until_visible_with_retry(analytics_page.overview, Attempts.THREE,TimeOut.TWO_SECONDS)
        overview_text_yesterday = analytics_page.get_element_text_cross_platform(analytics_page.overview, platform)
        impressions_text_yesterday = analytics_page.get_element_text_cross_platform(analytics_page.impressions, platform)
        new_followers_text_yesterday = analytics_page.get_element_text_cross_platform(analytics_page.new_followers,platform)
        mentions_text_yesterday = analytics_page.get_element_text_cross_platform(analytics_page.mentions, platform)
        profile_views_text_yesterday = analytics_page.get_element_text_cross_platform(analytics_page.profile_views,platform)
        posts_text_yesterday = analytics_page.get_element_text_cross_platform(analytics_page.posts, platform)
        assert OVERVIEW_HEADING in overview_text_yesterday
        assert IMPRESSIONS_HEADING in impressions_text_yesterday
        assert NEW_FOLLOWERS_HEADING in new_followers_text_yesterday
        assert MENTIONS_HEADING in mentions_text_yesterday
        assert PROFILE_VIEWS_HEADING in profile_views_text_yesterday
        assert POSTS_HEADING in posts_text_yesterday
    analytics_page.click_element(analytics_page.yesterday_heading)
    time_range_text = analytics_page.get_element_text_cross_platform(analytics_page.time_range_heading, platform)
    apply_button_text = analytics_page.get_element_text_cross_platform(analytics_page.apply_button, platform)
    yesterday_text = analytics_page.get_element_text_cross_platform(analytics_page.yesterday_heading, platform)
    assert TIME_RANGE_HEADING in time_range_text
    assert APPLY_BUTTON_HEADING in apply_button_text
    assert YESTERDAY_HEADING in yesterday_text
    # Validate last month analytics
    analytics_page.click_element(analytics_page.last_month_heading)
    analytics_page.click_element(analytics_page.apply_button)
    logger.info("📊 Applied Last Month filter")
    analytics_page.wait_until_visible_with_retry(analytics_page.last_month_heading,Attempts.THREE,TimeOut.TWO_SECONDS)
    analytics_page.is_element_displayed(analytics_page.last_month_heading)
    last_month_text = analytics_page.get_element_text_cross_platform(analytics_page.last_month_heading, platform)
    assert LAST_MONTH_HEADING in last_month_text
    try:
        data_unavailable_last_month = analytics_page.wait_until_visible_with_retry(
            analytics_page.last_month_data_unavailable, Attempts.THREE,TimeOut.TWO_SECONDS)
        if data_unavailable_last_month:
            data_unavailable_text_last_month = analytics_page.get_element_text_cross_platform(
                analytics_page.last_month_data_unavailable, platform)
            assert LAST_MONTH_DATA_UNAVAILABLE_HEADING in data_unavailable_text_last_month
    except TimeoutException:
        analytics_page.wait_until_visible_with_retry(analytics_page.overview, Attempts.THREE,TimeOut.TWO_SECONDS)
        overview_text_last_month = analytics_page.get_element_text_cross_platform(analytics_page.overview, platform)
        impressions_text_last_month = analytics_page.get_element_text_cross_platform(analytics_page.impressions,platform)
        new_followers_text_last_month = analytics_page.get_element_text_cross_platform(analytics_page.new_followers, platform)
        mentions_text_last_month = analytics_page.get_element_text_cross_platform(analytics_page.mentions, platform)
        profile_views_text_last_month = analytics_page.get_element_text_cross_platform(analytics_page.profile_views,platform)
        posts_text_last_month = analytics_page.get_element_text_cross_platform(analytics_page.posts, platform)
        # Scroll for Top Post section
        analytics_page.scroll_to_bottom(swipes=7)
        analytics_page.wait_until_visible_with_retry(analytics_page.top_post,Attempts.FIVE,TimeOut.THREE_SECONDS)
        assert TOP_POST_HEADING in analytics_page.get_element_text_cross_platform(analytics_page.top_post, platform)
        logger.info("🏆 Top Post validated for Last Month")
        assert OVERVIEW_HEADING in overview_text_last_month
        assert IMPRESSIONS_HEADING in impressions_text_last_month
        assert NEW_FOLLOWERS_HEADING in new_followers_text_last_month
        assert MENTIONS_HEADING in mentions_text_last_month
        assert PROFILE_VIEWS_HEADING in profile_views_text_last_month
        assert POSTS_HEADING in posts_text_last_month
        analytics_page.wait_and_click_element(analytics_page.home_button)
    analytics_page.wait_and_click_element(analytics_page.home_button)
    logger.info("🏠 Returned to Home from Analytics")






