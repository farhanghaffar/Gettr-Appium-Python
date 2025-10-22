import pytest
import allure 
from tests.mobile_app.pages.base_page import BasePage
from tests.mobile_app.pages.home_page import HomePage
from tests.mobile_app.pages.guest_user_page import GuestUserPage
from tests.mobile_app.utils.timers import TimeOut

@pytest.mark.guest_user
@pytest.mark.stage_1
@allure.epic("Guest User Functionality")
@allure.story("Guest User Content Creation and Navigation Restrictions")
@allure.title("Guest User Content Creation and Navigation Access Control (C649-C651)")
def test_guest_user_content_creation_and_navigation(app_driver, logger, platform, env):

    """
    Test Case 2: Guest User Content Creation and Navigation Restrictions
    
    Test Coverage:
    - C649: Verify guest cannot create a post
    - C650: Verify guest cannot access Following feed
    - C651: Verify guest prompted for sign-in when accessing Profile
    """
    
    # Test setup
    driver = app_driver["driver"]
    platform = app_driver["platform"]
    BasePage.init_base(driver, logger, platform)
    home_page = HomePage()
    guest_page = GuestUserPage()
    
    with allure.step("Step 1: Perform guest authentication"):
        logger.info("Starting Guest User Content Creation and Navigation Test")
        guest_page.perform_guest_authentication()
        logger.info("Guest authentication completed - user is now browsing as guest")
     
    with allure.step("C649: Verify guest cannot create a post"):
        logger.info("Testing C649: Guest cannot create posts")
        guest_page.test_c649_create_post_restriction()
        logger.info("✅ C649 PASSED: Guest cannot create posts")
     
    with allure.step("C650: Verify guest cannot access Following feed"):
        logger.info("Testing C650: Guest cannot access Following feed")
        guest_page.test_c650_following_feed_restriction()
        logger.info("✅ C650 PASSED: Guest cannot access Following feed")
     
    with allure.step("C651: Verify guest prompted for sign-in when accessing Profile"):
        logger.info("Testing C651: Guest prompted for sign-in on Profile access")
        guest_page.test_c651_profile_access_restriction()
        logger.info("✅ C651 PASSED: Guest prompted for sign-in when accessing Profile") 

        logger.info("✅ GUEST USER CONTENT CREATION AND NAVIGATION TEST COMPLETED SUCCESSFULLY")
        logger.info("✅ Test results:")
        logger.info("   ✓ C649: Cannot create posts")
        logger.info("   ✓ C650: Cannot access Following feed")
        logger.info("   ✓ C651: Prompted for sign-in on Profile access")

    # Attach final screenshot for documentation
    allure.attach(driver.get_screenshot_as_png(), 
                  name="Guest_User_Content_Navigation_Complete", 
                  attachment_type=allure.attachment_type.PNG)
