import pytest
import allure
from tests.mobile_app.pages.base_page import BasePage
from tests.mobile_app.pages.home_page import HomePage
from tests.mobile_app.pages.guest_user_page import GuestUserPage
from tests.mobile_app.utils.timers import TimeOut


@pytest.mark.guest_user
@pytest.mark.stage_1
@allure.epic("Guest User Functionality")
@allure.story("Guest User Search and Follow Restrictions")
@allure.title("Guest User Search Access and Follow Restrictions (C652-C653)")

def test_guest_user_search_and_follow_restrictions(app_driver, logger, platform, env):
    """
    Test Case 3: Guest User Search and Follow Restrictions
    
    Test Coverage:
    - C652: Verify guest can view search results (currently commented out)
    - C653: Verify guest cannot follow users
    """
    
    # Test setup
    driver = app_driver["driver"]
    platform = app_driver["platform"]
    BasePage.init_base(driver, logger, platform)
    home_page = HomePage()
    guest_page = GuestUserPage()
    
    with allure.step("Step 1: Perform guest authentication"):
        logger.info("Starting Guest User Search and Follow Restrictions Test")
        guest_page.perform_guest_authentication()
        logger.info("Guest authentication completed - user is now browsing as guest")
     
    # Note: C652 is currently commented out in the original test
    with allure.step("C652: Verify guest can view search results"):
        logger.info("Testing C652: Guest can view search results")
        guest_page.test_c652_search_functionality_access(platform)
        logger.info("✅ C652 PASSED: Guest can view search results")
     
    with allure.step("C653: Verify guest cannot follow users"):
        logger.info("Testing C653: Guest cannot follow users")
        guest_page.test_c653_follow_user_restriction()
        logger.info("✅ C653 PASSED: Guest cannot follow users")

        logger.info("✅ GUEST USER SEARCH AND FOLLOW RESTRICTIONS TEST COMPLETED SUCCESSFULLY")
        logger.info("✅ Test results:")
        logger.info("   ✓ C652: Can view search results (currently disabled)")
        logger.info("   ✓ C653: Cannot follow users")

    # Attach final screenshot for documentation
    allure.attach(driver.get_screenshot_as_png(), 
                  name="Guest_User_Search_Follow_Complete", 
                  attachment_type=allure.attachment_type.PNG)
