import pytest
import allure
from tests.mobile_app.pages.base_page import BasePage
from tests.mobile_app.pages.notifications_page import Notifications

@allure.epic("Notifications Module")
@allure.feature("Notifications UI Validation")
@allure.story("Complete Notifications Page UI Validation")
@pytest.mark.notifications
@pytest.mark.requires_login
@pytest.mark.stage_1
def test_notifications_page_comprehensive_ui_validation(app_driver, logger, platform, env):
   
    driver = app_driver["driver"]
    platform = app_driver["platform"]
    logger = app_driver["logger"]
    BasePage.init_base(driver, logger, platform)
    """
    Comprehensive UI validation test for Notifications page:
    - Verify notifications page elements
    - Test Live streams/Polls sections
    - Validate Post section with comprehensive interactions
    - Test create post functionality
    """ 
    
    logger.info("Starting comprehensive notifications UI validation test...")
     
    # Initialize page objects (login handled by @pytest.mark.requires_login)
    notifications_page = Notifications()
    
    try:
        with allure.step("Step 1: Navigate and Validate Notifications Page"):
            notifications_page.navigate_and_validate_notifications_page()

        with allure.step("Step 2: Validate Live Streams Section"):
            notifications_page.validate_livestreams_section()

        with allure.step("Step 3: Validate Polls Section"):
            notifications_page.validate_polls_section()

        with allure.step("Step 4: Validate Posts Section with Interactions"):
            notifications_page.validate_posts_section_with_interactions()

        with allure.step("Step 5: Validate Main Page Notifications"):
            notifications_page.validate_main_page_notifications()

        with allure.step("Step 6: Validate Create Post Options"):
            notifications_page.validate_create_post_options()

        logger.info("Comprehensive notifications UI validation completed successfully!")
        
 
    except Exception as e:
        logger.error(f"❌ Notifications UI validation failed: {e}")
        raise AssertionError(f"Notifications UI validation failed: {e}")
