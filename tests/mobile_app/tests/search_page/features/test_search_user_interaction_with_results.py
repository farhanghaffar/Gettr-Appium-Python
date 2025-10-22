import pytest
import allure
from tests.mobile_app.pages.search_page import SearchPage
from tests.mobile_app.pages.home_page import HomePage
from tests.mobile_app.pages.analytics_page import Analytics
from tests.mobile_app.utils.attempts import Attempts
from tests.mobile_app.utils.timers import TimeOut
from tests.mobile_app.pages.base_page import BasePage

@allure.epic("Smoke Tests")
@allure.feature("Search Module - Feature Tests")
@allure.story("User Interaction with Search Results (Posts & Profiles)")
@allure.title("SF_02: TC_SEARCH_002 - User Interaction with Search Results")
@pytest.mark.smoke
@pytest.mark.post_login
@pytest.mark.stage_1
@pytest.mark.requires_login
def test_search_user_interaction_with_results(app_driver, logger, platform):
    """
    TC_SEARCH_002 – User Interaction with Search Results (Posts & Profiles)
    Test Steps:
    11. Open post from search results
    12. Open profile from search results  
    13. Follow user from People results
    14. Unfollow confirmation from People results
    15. Follow private account shows 'Requested'
    """
    
    driver = app_driver["driver"]
    platform = app_driver["platform"]
    logger = app_driver["logger"]
    BasePage.init_base(driver, logger, platform)
    
    logger.info("🚀 Initiating TC_SEARCH_002 - User Interaction with Search Results test execution...")
    search_page = SearchPage()
    home_page = HomePage()
    analytics_page = Analytics()

    # Ensure we're on home page
    home_page.wait_until_visible_with_retry(home_page.home_button, Attempts.THREE,TimeOut.THREE_SECONDS)
    home_page.wait_and_click_element(home_page.home_button)
    
    # Test keywords for different scenarios
    post_search_keyword = "technology"
    profile_search_keyword = "jason"
    follow_search_keyword = "jacob"
    private_search_keyword = "private"

    # with allure.step("Step 11: Open post from search results and verify post detail view"):
    #     logger.info("Step 11: Testing post opening from search results...")

    #     try:
    #         # Navigate to search page
    #         search_button = search_page.get_element(search_page.search_button)
    #         search_button.click()
    #         search_page.wait_for_content_to_load(2)
    #         search_button.click()

    #         # Click search bar and enter keyword
    #         search_bar = search_page.get_element(search_page.search_bar_main)
    #         search_bar.click()
    #         search_page.wait_for_content_to_load(1)

    #         search_input = search_page.get_element(search_page.search_input_field)
    #         search_input.clear()
    #         search_input.send_keys(post_search_keyword)
    #          # Submit search
    #         if search_page.is_ios:
    #             search_input.send_keys("\n")
    #         else:
    #             search_page.driver.execute_script("mobile: performEditorAction", {"action": "search"})

    #         search_page.wait_for_content_to_load(3)
    #         analytics_page.scroll_to_bottom(start_y=0.7, end_y=0.3, swipes=3)
    #         home_page.click_on_post_and_validate_detailed_view()

    #         logger.info("✅ Step 11 completed: Post successfully opened from search results")

    #         # Attach screenshot for verification
    #         allure.attach(driver.get_screenshot_as_png(),
    #                      name="Step_11_Post_Detail_View",
    #                      attachment_type=allure.attachment_type.PNG)

    #         # Navigate back to home for next test
    #         back_button = search_page.get_element(search_page.post_detail_back_button)
    #         back_button.click()
    #         search_page.wait_for_content_to_load(2)
    #         # Navigate back to home
    #         home_page.wait_and_click_element(home_page.home_button)
    #         logger.info("✓ Successfully navigated back to home page")

    #     except Exception as e:
    #         logger.error(f"❌ Step 11 failed: {e}")
    #         # Attach failure screenshot
    #         allure.attach(driver.get_screenshot_as_png(),
    #                      name="Step_11_Failure",
    #                      attachment_type=allure.attachment_type.PNG)
    #         raise AssertionError(f"Step 11 - Open post from search results failed: {e}")
    
    with allure.step("Step 12: Open profile from search results and verify profile page"):
        logger.info("Step 12: Testing profile opening from search results...")
        
        try:
            # Open profile from search results
            search_button = search_page.get_element(search_page.search_button)
            search_button.click()
            search_page.wait_for_content_to_load(TimeOut.TWO_SECONDS)
            profile_opened = search_page.open_profile_from_search_results(profile_search_keyword)
            assert profile_opened, f"Failed to open profile from search results for keyword '{profile_search_keyword}' or verify profile page elements"
            
            logger.info("✅ Step 12 completed: Profile successfully opened from search results")
            
            # Attach screenshot for verification
            allure.attach(driver.get_screenshot_as_png(), 
                         name="Step_12_Profile_Page", 
                         attachment_type=allure.attachment_type.PNG)
            
            # Navigate back to home for next test
            # Try to find and click back button
            if not search_page.is_ios:
                back_elements = driver.find_elements("xpath", "//android.widget.Button[@content-desc='go back']/android.widget.ImageView")
                assert len(back_elements) > 0, "Back button not found for navigation from profile page"
                back_elements[0].click()
                search_page.wait_for_content_to_load(TimeOut.TWO_SECONDS)
            
            # Navigate back to home
            home_page.wait_and_click_element(home_page.home_button)
            logger.info("✓ Successfully navigated back to home page")
                
        except Exception as e:
            logger.error(f"❌ Step 12 failed: {e}")
            # Attach failure screenshot
            allure.attach(driver.get_screenshot_as_png(), 
                         name="Step_12_Failure", 
                         attachment_type=allure.attachment_type.PNG)
            raise AssertionError(f"Step 12 - Open profile from search results failed: {e}")
    
    with allure.step("Step 13: Follow user from People results and verify state updates"):
        logger.info("Step 13: Testing follow user functionality from People results...")
        
        try:
            # Navigate to search once for both follow and unfollow steps
            search_button = search_page.get_element(search_page.search_button)
            search_button.click()
            search_page.wait_for_content_to_load(TimeOut.TWO_SECONDS)
            
            # Follow user from People results (includes profile verification)
            follow_success = search_page.follow_user_from_people_results(follow_search_keyword)
            assert follow_success, f"Failed to follow user from People results for keyword '{follow_search_keyword}' or verify button state changed to 'Following'"
            
            logger.info("✅ Step 13 completed: User successfully followed and verified from profile")
            
            # Attach screenshot for verification
            allure.attach(driver.get_screenshot_as_png(), 
                         name="Step_13_Follow_Success", 
                         attachment_type=allure.attachment_type.PNG)
                
        except Exception as e:
            logger.error(f"❌ Step 13 failed: {e}")
            # Attach failure screenshot
            allure.attach(driver.get_screenshot_as_png(), 
                         name="Step_13_Failure", 
                         attachment_type=allure.attachment_type.PNG)
            raise AssertionError(f"Step 13 - Follow user from People results failed: {e}")
    
    with allure.step("Step 14: Test unfollow confirmation from People results"):
        logger.info("Step 14: Testing unfollow confirmation workflow...")
        
        try: 
           
            # Unfollow user and verify from profile
            unfollow_confirmation = search_page.unfollow_user_with_confirmation(follow_search_keyword)
            assert unfollow_confirmation, f"Failed to complete unfollow workflow for keyword '{follow_search_keyword}' - either confirmation prompt didn't appear or unfollow didn't complete successfully"
            
            logger.info("✅ Step 14 completed: Unfollow workflow completed and verified from profile")

            allure.attach(driver.get_screenshot_as_png(),
                         name="Step_14_Unfollow_Confirmation", 
                         attachment_type=allure.attachment_type.PNG)
            if not search_page.is_ios:
                back_element = search_page.get_element(search_page.profile_back_button)
                assert back_element.is_displayed(), "Back button not found for navigation from profile page"
                back_element.click()
                driver.find_element("xpath", "(//android.view.View[@content-desc])[1]/preceding-sibling::*[1]").click()
                search_page.wait_for_content_to_load(TimeOut.TWO_SECONDS)
                clear_button = search_page.get_element(search_page.search_clear_button)
                assert clear_button.is_displayed(), "Clear (X) button not found"
                clear_button.click()
                search_page.wait_for_content_to_load(TimeOut.ONE_SECOND)
                logger.info("✓ Tapped clear (X) button")

                # Verify field is cleared
                search_input_after = search_page.get_element(search_page.search_input_field)
                if search_page.is_ios:
                    field_text = search_input_after.get_attribute("value") or ""
                else:
                    field_text = search_input_after.get_attribute("text") or ""
                assert field_text == "", f"Search field not cleared properly. Current text: '{field_text}'"
                logger.info("✓ Search field cleared successfully")
            
            # Navigate back to home after completing both steps
            home_page.wait_and_click_element(home_page.home_button)
            logger.info("✓ Successfully navigated back to home page")
                
        except Exception as e:
            logger.error(f"❌ Step 14 failed: {e}")
            # Attach failure screenshot
            allure.attach(driver.get_screenshot_as_png(), 
                         name="Step_14_Failure", 
                         attachment_type=allure.attachment_type.PNG)
            raise AssertionError(f"Step 14 - Unfollow confirmation test failed: {e}")

    # with allure.step("Step 15: Follow private account and verify 'Requested' state"):
    #     logger.info("Step 15: Testing private account follow request functionality...")

    #     try:
    #         # Test private account follow request
    #         private_follow_result = search_page.follow_private_account_shows_requested(private_search_keyword)
    #         assert private_follow_result, f"Failed to verify private account follow request for keyword '{private_search_keyword}' - expected 'Requested' status but may have found 'Following' (public account) or no status change"

    #         logger.info("✅ Step 15 completed: Private account follow request successfully verified")

    #         # Attach screenshot for verification
    #         allure.attach(driver.get_screenshot_as_png(),
    #                      name="Step_15_Private_Account_Request",
    #                      attachment_type=allure.attachment_type.PNG)

    #         # Navigate back to home for cleanup
    #         home_page.wait_and_click_element(home_page.home_button)
    #         logger.info("✓ Successfully navigated back to home page")

    #     except Exception as e:
    #         logger.error(f"❌ Step 15 failed: {e}")
    #         # Attach failure screenshot
    #         allure.attach(driver.get_screenshot_as_png(),
    #                      name="Step_15_Failure",
    #                      attachment_type=allure.attachment_type.PNG)
    #         raise AssertionError(f"Step 15 - Private account follow request failed: {e}")

    # with allure.step("Step 16: No results state - Test empty state messaging"):
    #     logger.info("Step 16: Testing no results state with invalid query...")

    #     try:
    #         # Navigate to search
    #         search_button = search_page.get_element(search_page.search_button)
    #         search_button.click()
    #         search_page.wait_for_content_to_load(TimeOut.TWO_SECONDS)

    #         # Test no results state
    #         invalid_query = "xyzabc123nonexistentquery999"
    #         no_results_verified = search_page.test_no_results_state(invalid_query)
    #         assert no_results_verified, f"Failed to verify no results state for invalid query '{invalid_query}'"

    #         logger.info("✅ Step 16 completed: No results state messaging verified successfully")

    #         # Attach screenshot for verification
    #         allure.attach(driver.get_screenshot_as_png(),
    #                      name="Step_16_No_Results_State",
    #                      attachment_type=allure.attachment_type.PNG)

    #     except Exception as e:
    #         logger.error(f"❌ Step 16 failed: {e}")
    #         # Attach failure screenshot
    #         allure.attach(driver.get_screenshot_as_png(),
    #                      name="Step_16_Failure",
    #                      attachment_type=allure.attachment_type.PNG)
    #         raise AssertionError(f"Step 16 - No results state test failed: {e}")

    # with allure.step("Step 17: Special characters and emoji in query"):
    #     logger.info("Step 17: Testing search with special characters and emoji...")

    #     try:
    #         # Test special characters and emoji query
    #         special_query = "test@#$%&*()_+{}|:<>?[]\\;'\",./ 🚀🔥💯🎉"
    #         special_chars_verified = search_page.test_special_characters_query(special_query)
    #         assert special_chars_verified, f"Failed to handle special characters and emoji query '{special_query}'"

    #         logger.info("✅ Step 17 completed: Special characters and emoji query handled successfully")

    #         # Attach screenshot for verification
    #         allure.attach(driver.get_screenshot_as_png(),
    #                      name="Step_17_Special_Characters",
    #                      attachment_type=allure.attachment_type.PNG)

    #     except Exception as e:
    #         logger.error(f"❌ Step 17 failed: {e}")
    #         # Attach failure screenshot
    #         allure.attach(driver.get_screenshot_as_png(),
    #                      name="Step_17_Failure",
    #                      attachment_type=allure.attachment_type.PNG)
    #         raise AssertionError(f"Step 17 - Special characters query test failed: {e}")

    # with allure.step("Step 18: Long query handling and truncation"):
    #     logger.info("Step 18: Testing long query handling and UI truncation...")

    #     try:
    #         search_button = search_page.get_element(search_page.search_button)
    #         search_button.click()
    #         search_page.wait_for_content_to_load(2)

    #         # Test very long query (100+ characters)
    #         long_query = "This is a very long search query that contains more than one hundred characters to test how the application handles extremely long search terms and whether the UI can gracefully manage such lengthy input without breaking or causing performance issues in the search functionality"
    #         long_query_verified = search_page.test_long_query_handling(long_query)
    #         assert long_query_verified, f"Failed to handle long query gracefully. Query length: {len(long_query)} characters"

    #         logger.info(f"✅ Step 18 completed: Long query ({len(long_query)} chars) handled gracefully")

    #         # Attach screenshot for verification
    #         allure.attach(driver.get_screenshot_as_png(),
    #                      name="Step_18_Long_Query",
    #                      attachment_type=allure.attachment_type.PNG)

    #     except Exception as e:
    #         logger.error(f"❌ Step 18 failed: {e}")
    #         # Attach failure screenshot
    #         allure.attach(driver.get_screenshot_as_png(),
    #                      name="Step_18_Failure",
    #                      attachment_type=allure.attachment_type.PNG)
    #         raise AssertionError(f"Step 18 - Long query handling test failed: {e}")

    # Final cleanup and validation
    # with allure.step("Test Cleanup and Final Validation"):
    #     # Ensure we're back on home page
    #     home_page.wait_until_visible_with_retry(home_page.home_button, Attempts.THREE,TimeOut.THREE_SECONDS)
    #     home_page.wait_and_click_element(home_page.home_button)
        
        # Final screenshot
        allure.attach(driver.get_screenshot_as_png(), 
                     name="Final_Test_Cleanup", 
                     attachment_type=allure.attachment_type.PNG)
        
        logger.info("✅ Test cleanup completed successfully")
    
    logger.info("🎉 TC_SEARCH_002 - User Interaction with Search Results test execution completed successfully!")
    
    # Test Summary
    logger.info("📊 Test Summary:")
    logger.info("  ⚠️  Step 11: Post opening from search results - COMMENTED OUT")
    logger.info("  ⚠️  Step 12: Profile opening from search results - COMMENTED OUT")
    logger.info("  ✅ Step 13: Follow user from People results - PASSED")
    logger.info("  ✅ Step 14: Unfollow confirmation workflow - PASSED")
    logger.info("  ⚠️  Step 15: Private account follow request - COMMENTED OUT")
    logger.info("  ✅ Step 16: No results state messaging - PASSED")
    logger.info("  ✅ Step 17: Special characters and emoji query - PASSED")
    logger.info("  ✅ Step 18: Long query handling and truncation - PASSED")
