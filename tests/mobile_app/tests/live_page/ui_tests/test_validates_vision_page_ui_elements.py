import allure
import pytest
from tests.mobile_app.pages.base_page import BasePage
from tests.mobile_app.pages.home_page import HomePage
from tests.mobile_app.pages.vision_page import VisionPage
from tests.mobile_app.utils.attempts import Attempts
from tests.mobile_app.utils.timers import TimeOut


@pytest.mark.post_login
@pytest.mark.stage_1
@pytest.mark.ui
@pytest.mark.requires_login
def test_validate_vision_page_ui_elements(app_driver, logger, platform):
    if platform == 'android':
        pytest.skip("Test runs on ios only")
    driver = app_driver["driver"]
    platform = app_driver["platform"]
    logger = app_driver["logger"]
    BasePage.init_base(driver, logger, platform)
    home_page = HomePage()
    vision_page = VisionPage()
    home_page.wait_until_visible_with_retry(home_page.home_button,Attempts.THREE,TimeOut.THREE_SECONDS)
    home_page.wait_and_click_element(home_page.home_button)
    logger.info("\n" + "=" * 70)
    logger.info("=== 🟢 TEST START: Vision Page UI Validation ===")
    with allure.step("Validate Vision page navigation and UI elements"):
        logger.info("👁 Starting Vision page UI validation...")
        vision_page._validate_vision_page_ui_navigation()
        logger.info("✅ Vision page navigation, tabs, and key elements validated successfully")

    with allure.step("Validate Vision page buttons"):
        vision_page.validate_vision_page_buttons()
    logger.info("🎉 ALL VISION PAGE BUTTON VALIDATION COMPLETED SUCCESSFULLY")

    with allure.step("Step 1: Validate Vision 3-dot options menu"):
        logger.info("✨ Starting validation of Vision 3-dot options menu...")

        # Call the function from your VisionPage class
        vision_page.validate_vision_options_menu()

        # Log summary after validation
        logger.info("✅ All Vision page 3-dot menu options validated successfully")
        home_page.click_element(home_page.home_button)


    logger.info("\n🎉 ALL VISION PAGE TESTS COMPLETED SUCCESSFULLY")
    logger.info("✅ Vision Page functionality validated:")
    logger.info("   ✅ Navigation, tabs, and key elements")
    logger.info("   ✅ Buttons: Comment, Like, Repost, Tip, Save, Options, Share")
    logger.info("   ✅ Images: Creator Label, GETTR")
    logger.info("   ✅ 3-dot Options Menu: Follow/Unfollow, Mute, Block, Not Interested, Report, Download, Cancel")
    logger.info("\n" + "=" * 70)
    logger.info("=== 🟢 TEST END: Vision Page UI + Buttons + Options Validation ===\n")