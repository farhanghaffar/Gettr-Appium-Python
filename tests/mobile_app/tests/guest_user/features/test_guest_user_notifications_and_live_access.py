import pytest
import allure
from tests.mobile_app.pages.base_page import BasePage
from tests.mobile_app.pages.home_page import HomePage
from tests.mobile_app.pages.guest_user_page import GuestUserPage
from tests.mobile_app.utils.timers import TimeOut


@pytest.mark.guest_user
@pytest.mark.stage_1
@allure.epic("Guest User Functionality")
@allure.story("Guest User Notifications and Live Stream Access")
@allure.title("Guest User Notifications Restrictions and Live Stream Access (C654-C655)")
def test_guest_user_notifications_and_live_access(app_driver, logger, platform, env):
    """
    Test Case 4: Guest User Notifications and Live Stream Access
    
    Test Coverage:
    - C654: Verify guest can view Live streams (currently commented out)
    - C655: Verify guest cannot access notifications
    """
    
    # Test setup
    driver = app_driver["driver"]
    platform = app_driver["platform"]
    BasePage.init_base(driver, logger, platform)
    home_page = HomePage()
    guest_page = GuestUserPage()
    
    with allure.step("Step 1: Perform guest authentication"):
        logger.info("Starting Guest User Notifications and Live Access Test")
        guest_page.perform_guest_authentication()
        logger.info("Guest authentication completed - user is now browsing as guest")
     
    with allure.step("C655: Verify guest cannot access notifications"):
        logger.info("Testing C655: Guest cannot access notifications")
        guest_page.test_c655_notifications_restriction()
        logger.info("✅ C655 PASSED: Guest cannot access notifications")
    
    # Note: C654 is currently commented out in the original test
    with allure.step("C654: Verify guest can view Live streams"):
        logger.info("Testing C654: Guest can view Live streams")
        guest_page.test_c654_live_streams_access()
        logger.info("✅ C654 PASSED: Guest can view Live streams")

        
        logger.info("✅ GUEST USER NOTIFICATIONS AND LIVE ACCESS TEST COMPLETED SUCCESSFULLY")
        logger.info("✅ Test results:")
        logger.info("   ✓ C654: Can view Live streams (currently disabled)")
        logger.info("   ✓ C655: Cannot access notifications")

    # Attach final screenshot for documentation
    allure.attach(driver.get_screenshot_as_png(), 
                  name="Guest_User_Notifications_Live_Complete", 
                  attachment_type=allure.attachment_type.PNG)
