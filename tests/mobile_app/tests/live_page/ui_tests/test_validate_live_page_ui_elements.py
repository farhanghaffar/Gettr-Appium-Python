import allure
import pytest
from tests.mobile_app.pages.base_page import BasePage
from tests.mobile_app.pages.home_page import HomePage
from tests.mobile_app.pages.live_page import LivePage
from tests.mobile_app.utils.attempts import Attempts
from tests.mobile_app.utils.timers import TimeOut


@pytest.mark.post_login
@pytest.mark.stage_1
@pytest.mark.ui
@pytest.mark.requires_login
def test_validate_live_page_ui_elements(app_driver, logger, platform):
    if platform == 'android':
        pytest.skip("Test runs on ios only")
    driver = app_driver["driver"]
    platform = app_driver["platform"]
    logger = app_driver["logger"]
    BasePage.init_base(driver, logger, platform)
    home_page = HomePage()
    live_page = LivePage()
    home_page.wait_until_visible_with_retry(home_page.home_button,Attempts.THREE,TimeOut.THREE_SECONDS)
    home_page.wait_and_click_element(home_page.home_button)
    logger.info("=" * 60)
    logger.info("=== TEST START: Live Page UI Validation ===")
    logger.info("=" * 60)

    with allure.step("Validate Live page navigation and UI elements"):
        results = live_page._validate_live_page_ui_validation()
        assert results["side_menu_button"], "Side menu button validation failed"
        assert results["live_tab"], "Live tab validation failed"
        assert results["search_icon"], "Search icon validation failed"
        assert results["video_icon"], "Video icon validation failed"
        logger.info(f"📊 Creator labels count: {results['creator_labels_count']}")

    with allure.step("Validate Live stream action menus (Streams menu + Sort/Filter menu)"):
        results = live_page._validate_live_stream_action_menus()

        # Validate Streams menu options
        assert results["streams_menu"]["for_you"], "'Live streams for you' option validation failed"
        assert results["streams_menu"]["watch_history"], "'Watch history' option validation failed"
        assert results["streams_menu"]["downloads"], "'Download' option validation failed"
        assert results["streams_menu"]["cancel"], "'Cancel' option in Streams menu validation failed"
        logger.info("✅ Streams menu validation passed")

        # Validate Sort/Filter menu options
        assert results["sort_filter_menu"]["recently_started"], "'Recently started' option validation failed"
        assert results["sort_filter_menu"]["view_high_to_low"], "'View (High to Low)' option validation failed"
        assert results["sort_filter_menu"]["cancel"], "'Cancel' option in Sort/Filter menu validation failed"
        logger.info("✅ Sort/Filter menu validation passed")

    logger.info("🎉 Live stream action menus test completed successfully")

    with allure.step("Validate Live page trending tags"):
        logger.info("⚙️ Validating all live page present tags...")
        tags = live_page.get_all_live_page_tags()
        assert tags, "❌ No trending tags found on Live page"
        live_page.validate_tags_visibility(tags)
        logger.info(f"🏷️ Live page tags validated successfully. Total tags: {len(tags)}")

    with allure.step("Validate Live page post context menu (3-dot button + options)"):
        logger.info("⚙️ Starting validation of Live page post context menu...")
        live_page.validate_and_open_post_context_menu()
        logger.info("✅ Context menu button validated, clicked, and options verified successfully")
    logger.info("🎉 Live page post context menu test completed successfully")

    logger.info("🎉 ALL LIVE PAGE TESTS COMPLETED SUCCESSFULLY")
    logger.info("✅ Live Page functionality validated:")

    logger.info("   ✅ Navigation and core UI elements are visible and functional")
    logger.info("   ✅ Streams menu and Sort/Filter menu options are present and working")
    logger.info("   ✅ Trending tags are displayed and correctly visible on the Live page")
    logger.info("   ✅ Post context menu (3-dot button) and all its options are validated")
    logger.info("   ✅ Cancel buttons correctly close menus where applicable")
    logger.info("   🎯 All validations passed and Live Page is functioning as expected")
    logger.info("=" * 60)
    logger.info("=== 🟢 TEST END:✅✅ Live Page UI Validation ===")
    logger.info("=" * 60)