import pytest
import allure
import time
from tests.mobile_app.pages.base_page import BasePage
from tests.mobile_app.pages.home_page import HomePage
from tests.mobile_app.pages.guest_user_page import GuestUserPage
from tests.mobile_app.utils.timers import TimeOut


@pytest.mark.guest_user
@pytest.mark.stage_1
@allure.epic("Guest User Functionality")
@allure.story("Guest User Explore Feed and Post Interactions")
@allure.title("Guest User Explore Feed Access and Post Interaction Restrictions (C647-C648)")
def test_guest_user_explore_and_post_interactions(app_driver, logger, platform, env):
    """
    Test Case 1: Guest User Explore Feed Access and Post Interaction Restrictions
    
    Test Coverage:
    - C647: Verify guest can view Explore feed
    - C648: Verify guest cannot like/comment/repost posts
    """
    
    # Test setup
    driver = app_driver["driver"]
    platform = app_driver["platform"]
    BasePage.init_base(driver, logger, platform)
    home_page = HomePage()
    guest_page = GuestUserPage()
    
    with allure.step("Step 1: Perform guest authentication"):
        logger.info("Starting Guest User Explore Feed and Post Interactions Test")
        guest_page.perform_guest_authentication()
        logger.info("Guest authentication completed - user is now browsing as guest")
     
    with allure.step("C647: Verify guest can view Explore feed"):
        logger.info("Testing C647: Guest can view Explore feed")
        guest_page.test_c647_explore_feed_access()
        logger.info("✅ C647 PASSED: Guest can view Explore feed")
     
    with allure.step("C648: Verify guest cannot like/comment/repost posts"):
        logger.info("Testing C648: Guest cannot interact with posts")
        guest_page.test_c648_post_interaction_restrictions()
        logger.info("✅ C648 PASSED: Guest cannot like/comment/repost posts")

        logger.info("✅ GUEST USER EXPLORE AND POST INTERACTIONS TEST COMPLETED SUCCESSFULLY")
        logger.info("✅ Test results:")
        logger.info("   ✓ C647: Can view Explore feed")
        logger.info("   ✓ C648: Cannot interact with posts")

    # Attach final screenshot for documentation
    allure.attach(driver.get_screenshot_as_png(), 
                  name="Guest_User_Explore_Post_Interactions_Complete", 
                  attachment_type=allure.attachment_type.PNG)
