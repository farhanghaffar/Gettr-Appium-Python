import pytest
import allure
from tests.mobile_app.pages.base_page import BasePage
from tests.mobile_app.pages.home_page import HomePage
from tests.mobile_app.pages.guest_user_page import GuestUserPage
from tests.mobile_app.utils.timers import TimeOut


@pytest.mark.guest_user
@allure.epic("Guest User Functionality")
@allure.story("Guest User Access Control and Restrictions")
@allure.title("Guest User Access Control Validation (C647-C656)")
@pytest.mark.order("first")
@pytest.mark.android_only
def test_guest_user_access_control_validation(app_driver, logger, platform, env):
    """
    Complete guest user access control validation 
    """
    if platform == 'android':
        pytest.skip("Test runs on ios only")
    # Test setup
    driver = app_driver["driver"]
    platform = app_driver["platform"]
    BasePage.init_base(driver, logger, platform)
    home_page = HomePage()
    guest_page = GuestUserPage()
    
    with allure.step("Step 1: Perform guest authentication"):
        logger.info("Starting Comprehensive Guest User Test")
        guest_page.perform_guest_authentication(env)
        logger.info("Guest authentication completed - user is now browsing as guest")
    home_page.click_element(home_page.live_stream_banner)
    with allure.step("C647: Verify guest can view Explore feed"):
        guest_page.test_c647_explore_feed_access()

    with allure.step("C648: Verify guest cannot like/comment/repost posts"):
        guest_page.test_c648_post_interaction_restrictions(env)

    with allure.step("C649: Verify guest cannot create a post"):
        guest_page.test_c649_create_post_restriction(env)
    #
    with allure.step("C650: Verify guest cannot access Following feed"):
        guest_page.test_c650_following_feed_restriction(env)

    with allure.step("C651: Verify guest prompted for sign-in when accessing Profile"):
        guest_page.test_c651_profile_access_restriction(env)
    if platform=="ios":
        guest_page.dismiss_sign_in_popup()
    with allure.step("C652: Verify guest can view search results"):
        guest_page.test_c652_search_functionality_access(platform)

    with allure.step("C653: Verify guest cannot follow users"):
        guest_page.test_c653_follow_user_restriction(env)
    if platform=="ios":
        guest_page.dismiss_sign_in_popup()
    with allure.step("C655: Verify guest cannot access notifications"):
        guest_page.test_c655_notifications_restriction(env)

    with allure.step("C654: Verify guest can view Live streams"):
        guest_page.test_c654_live_streams_access(env)

    with allure.step("Final Validation: Ensure guest is still on home page"):
        logger.info("🏁 Performing final validation...")

        # Ensure we're back on home page
        try:
            home_button = home_page.get_element(home_page.home_button)
            # home_button.click()
            home_page.wait_for_content_to_load(TimeOut.TWO_SECONDS)
        except:
            pass

        # Final check - Explore tab should be visible
        guest_page.dismiss_sign_in_popup(env)
        explore_tab_final = home_page.get_element(home_page.explore_tab)
        assert explore_tab_final.is_displayed(), "Explore tab not visible - test may have failed"

        logger.info("✅ ALL GUEST USER TESTS COMPLETED SUCCESSFULLY")
        logger.info("✅ Guest user functionality validated:")
        logger.info("   ✓ C647: Can view Explore feed")
        logger.info("   ✓ C648: Cannot interact with posts")
        logger.info("   ✓ C649: Cannot create posts")
        logger.info("   ✓ C650: Cannot access Following feed")
        logger.info("   ✓ C651: Prompted for sign-in on Profile access")
        logger.info("   ✓ C652: Can view search results")
        logger.info("   ✓ C653: Cannot follow users")
        logger.info("   ✓ C655: Cannot access notifications")


    # Attach final screenshot for documentation
    allure.attach(driver.get_screenshot_as_png(),
                  name="Guest_User_Comprehensive_Test_Complete",
                  attachment_type=allure.attachment_type.PNG)
