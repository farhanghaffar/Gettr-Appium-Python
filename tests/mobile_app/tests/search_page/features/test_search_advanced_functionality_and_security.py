import pytest
import allure 
from tests.mobile_app.pages.search_page import SearchPage
from tests.mobile_app.pages.home_page import HomePage
from tests.mobile_app.utils.attempts import Attempts
from tests.mobile_app.utils.timers import TimeOut
from tests.mobile_app.pages.base_page import BasePage


@allure.epic("Smoke Tests")
@allure.feature("Search Module - Feature Tests")
@allure.story("Advanced Search Functionality and Security Validation")
@allure.title("TC_SEARCH_003: Advanced Search Functionality, Performance & Security Validation")
@pytest.mark.smoke
@pytest.mark.post_login
@pytest.mark.stage_1
@pytest.mark.requires_login
def test_search_advanced_functionality_and_security(app_driver, logger, platform):
    driver = app_driver["driver"]
    platform = app_driver["platform"]
    logger = app_driver["logger"]
    
    # Initialize BasePage with driver, logger, and platform
    BasePage.init_base(driver, logger, platform)
    
    logger.info("🚀 Initiating TC_SEARCH_003 - Advanced Search Functionality & Security test execution...")
    search_page = SearchPage()
    home_page = HomePage()
    
    # Test keywords
    hashtag_keyword = "technology" 
    performance_keyword = "america"
    
    # Step 0: Robust session validation and recovery
    logger.info("🔍 Step 0: Validating session and ensuring home page access...")
    
    max_attempts = 3
    for attempt in range(max_attempts):
        try:
            # Try to access home button with extended timeout and retries
            home_page.wait_until_visible_with_retry(home_page.home_button, Attempts.TEN,TimeOut.TWO_SECONDS)
            home_page.wait_and_click_element(home_page.home_button)
            logger.info(f"✓ Successfully accessed home page on attempt {attempt + 1}")
            break
        except Exception as e:
            logger.warning(f"⚠️ Attempt {attempt + 1} failed to access home page: {e}")

            if attempt < max_attempts - 1:
                # Try session recovery methods
                try:
                    # Check if session is still responsive
                    current_activity = driver.current_activity
                    logger.info(f"Session still responsive - current activity: {current_activity}")

                    # Try alternative recovery
                    logger.info("Attempting session recovery...")
                    import time
                    time.sleep(TimeOut.THREE_SECONDS)  # Wait for any transitions

                    # Verify session by finding any element
                    driver.find_element("xpath", "//android.widget.ImageView")
                    logger.info("✓ Session appears responsive, retrying home navigation...")

                except Exception as recovery_error:
                    logger.error(f"❌ Session appears corrupted: {recovery_error}")
                    if attempt == max_attempts - 1:
                        pytest.fail(f"Session corruption detected - cannot proceed with test after {max_attempts} attempts")
            else:
                pytest.fail(f"Failed to access home page after {max_attempts} attempts - session may be corrupted")

    with allure.step("Step 1: Test hashtag navigation from post card"):
        logger.info("Step 1: Testing hashtag navigation from post detail view...")

        try:
            # Use the hashtag navigation method from SearchPage
            hashtag_result = search_page.navigate_via_hashtag_from_post_detail(hashtag_keyword)

            # Validate results
            assert hashtag_result["navigation_success"], "Hashtag navigation failed"
            assert hashtag_result["posts_count"] > 0, "No posts found in hashtag results"

            logger.info("✅ Step 1 completed: Hashtag navigation from post detail successful")
            logger.info(f"  - Clicked hashtag: #{hashtag_result['clicked_hashtag']}")
            logger.info(f"  - Posts found: {hashtag_result['posts_count']}")
            logger.info(f"  - Original workflow: {hashtag_result['original_workflow']['hashtag']}")
            # Attach screenshot for verification
            allure.attach(driver.get_screenshot_as_png(),
                         name="Step_1_Hashtag_Navigation",
                         attachment_type=allure.attachment_type.PNG)

            # Navigate back to home for next step
            # home_page.smart_click(home_page.go_back, home_page.go_back_from_other_profile)
            # home_page.smart_click(home_page.cancel_button, home_page.go_back)
            # home_page.wait_and_click_element(home_page.cancel_button)
            home_page.wait_and_click_element(home_page.home_button)

        except Exception as e:
            logger.error(f"❌ Step 1 failed: {e}")
            allure.attach(driver.get_screenshot_as_png(),
                         name="Step_1_Failure",
                         attachment_type=allure.attachment_type.PNG)
            raise AssertionError(f"Step 1 - Hashtag navigation from post card failed: {e}")

    with allure.step("Step 2: Test share functionality on search result posts"):
        logger.info("Step 2: Testing share functionality on search result posts...")

        try:
            # Ensure we're on home page before starting share test
            home_page.wait_until_visible_with_retry(home_page.home_button, Attempts.THREE,TimeOut.THREE_SECONDS)
            home_page.wait_and_click_element(home_page.home_button)

            # Use the share functionality method from SearchPage
            share_result = search_page.share_search_result_post(hashtag_keyword)

            # Validate results
            assert share_result["share_options_validated"], "Share options validation failed"
            assert share_result["posts_found"] > 0, "No posts found for sharing"

            logger.info("✅ Step 2 completed: Share functionality validation successful")
            logger.info(f"  - Search keyword: '{share_result['search_keyword']}'")
            logger.info(f"  - Posts found: {share_result['posts_found']}")
            logger.info("  - Share options validated: Send on GETTR, X, Facebook, Copy Link")

            # Attach screenshot for verification
            allure.attach(driver.get_screenshot_as_png(),
                         name="Step_2_Share_Functionality",
                         attachment_type=allure.attachment_type.PNG)

            # Navigate back to home
            home_page.wait_and_click_element(home_page.home_button)

        except Exception as e:
            logger.error(f"❌ Step 2 failed: {e}")
            allure.attach(driver.get_screenshot_as_png(),
                         name="Step_2_Failure",
                         attachment_type=allure.attachment_type.PNG)
            raise AssertionError(f"Step 2 - Share search result post failed: {e}")

    with allure.step("Step 3: Test search performance - response time validation"):
        logger.info("Step 3: Testing search performance and response time...")
        
        try:
            # Use the performance testing method from SearchPage
            performance_result = search_page.measure_search_response_time(performance_keyword, acceptable_limit=200)
            
            # Validate results
            assert performance_result["performance_passed"], "Search performance test failed"
            assert performance_result["response_time"] <= 30, f"Response time ({performance_result['response_time']}s) exceeded limit"
            assert performance_result["posts_found"] > 0, "No search results found"
            
            logger.info("✅ Step 3 completed: Search performance validation successful")
            logger.info(f"  - Search keyword: '{performance_result['search_keyword']}'")
            logger.info(f"  - Response time: {performance_result['response_time']} seconds")
            logger.info(f"  - Acceptable limit: {performance_result['acceptable_limit']} seconds")
            logger.info(f"  - Posts found: {performance_result['posts_found']}")
            
            # Attach screenshot for verification
            allure.attach(driver.get_screenshot_as_png(), 
                         name="Step_3_Performance_Test", 
                         attachment_type=allure.attachment_type.PNG)
            
            # Navigate back to home
            home_page.wait_and_click_element(home_page.home_button)
            
        except Exception as e:
            logger.error(f"❌ Step 3 failed: {e}")
            allure.attach(driver.get_screenshot_as_png(), 
                         name="Step_3_Failure", 
                         attachment_type=allure.attachment_type.PNG)
            raise AssertionError(f"Step 3 - Search performance validation failed: {e}")

    with allure.step("Step 4: Test search security - query injection handling"):
        logger.info("Step 4: Testing search security against injection attacks...")
        
        try:
            # Use the security testing method from SearchPage
            security_result = search_page.test_query_injection_security()
            
            # Validate results
            assert security_result["all_passed"], "Security injection tests failed"
            assert security_result["patterns_tested"] > 0, "No security patterns were tested"
            
            logger.info("✅ Step 4 completed: Search security validation successful")
            logger.info(f"  - Patterns tested: {security_result['patterns_tested']}")
            logger.info("  - All injection tests passed: App remained responsive")
            
            # Log individual results
            for result in security_result["results"]:
                status = "✅ PASSED" if result.get("security_passed") else "❌ FAILED"
                logger.info(f"    - Pattern: '{result['pattern']}' - {status}")
            
            # Attach screenshot for verification
            allure.attach(driver.get_screenshot_as_png(), 
                         name="Step_4_Security_Test", 
                         attachment_type=allure.attachment_type.PNG)
            
            # Navigate back to home
            # home_page.wait_and_click_element(home_page.home_button)
            
        except Exception as e:
            logger.error(f"❌ Step 4 failed: {e}")
            allure.attach(driver.get_screenshot_as_png(), 
                         name="Step_4_Failure", 
                         attachment_type=allure.attachment_type.PNG)
            raise AssertionError(f"Step 4 - Search security validation failed: {e}")

    with allure.step("Validate all advanced search functionalities completed successfully"):
        logger.info("🎯 Validating overall test completion...")
        
        # Final validation
        logger.info("✅ All advanced search functionality tests completed successfully:")
        logger.info("  ✓ Hashtag navigation from post detail view")
        logger.info("  ✓ Share functionality with options validation")
        logger.info("  ✓ Search performance within acceptable limits")
        logger.info("  ✓ Security injection handling")
        
        # Attach final screenshot
        allure.attach(driver.get_screenshot_as_png(), 
                     name="Test_Completion_Success", 
                     attachment_type=allure.attachment_type.PNG)
        logger.info("🏆 TC_SEARCH_003 - Advanced Search Functionality & Security test execution completed successfully!")

    # with allure.step("Test Cleanup: Navigate back to home page"):
    #     try:
    #         home_page.wait_and_click_element(home_page.home_button)
    #         logger.info("Successfully navigated back to home page")
    #     except Exception as e:
    #         logger.warning(f"Cleanup navigation warning: {e}")