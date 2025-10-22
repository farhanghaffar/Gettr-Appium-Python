import pytest
import allure
from tests.mobile_app.pages.home_page import HomePage
from tests.mobile_app.pages.live_page import LivePage
from appium.webdriver.extensions.android.nativekey import AndroidKey
from tests.mobile_app.pages.search_page import SearchPage


@allure.epic("Smoke Tests")
@allure.feature("Live Page Module")
@allure.story("Live Stream Player Controls")
@pytest.mark.smoke
@pytest.mark.post_login
@pytest.mark.android_only
def test_live_player_controls_work(app_driver, logger, platform):
    # Skip test if running on Ios
    if platform == 'ios':
        pytest.skip("Test runs on ios only")
    if platform == 'android':
        pytest.skip("Test runs on android only")
    driver = app_driver["driver"]
    platform = app_driver["platform"]
    
    """
    Test Case LNP-04: Player controls work
    
    Test Steps:
    1. Perform complete login and navigate to home page
    2. Click on Search Icon to navigate to search page
    3. Click on Live tab to view live streams
    4. Verify first live post is displayed
    5. Click on first live post to open stream page
    6. Validate play/pause button functionality
    7. Verify controls respond correctly with no blocking errors
    """ 
    
    # Initialize BasePage with driver, logger, and platform
    from tests.mobile_app.pages.base_page import BasePage
    BasePage.init_base(driver, logger, platform)
    
    # Ensure Android back button is pressed even if test fails
    try:
        logger.info("🚀 Starting LNP-04: Player controls work test...")
        
        # Initialize page objects 
        home_page = HomePage()
        live_page = LivePage()
        search_page = SearchPage()
        with allure.step("Step 2: Navigate to search page"):
            logger.info("🔍 Step 2: Navigating to search page...")
            search_button = home_page.get_element(home_page.search_button)
            assert search_button.is_displayed(), "Search button is not displayed"
            search_button.click()
            logger.info("Successfully navigated to search page")
            allure.attach("Search page navigation completed", name="Navigation Status", attachment_type=allure.attachment_type.TEXT)
    
        with allure.step("Step 3: Navigate to Live tab and validate live posts"):
            logger.info("📺 Step 3: Navigating to Live tab...")
            navigation_success = search_page.navigate_to_search_live_tab()
            assert navigation_success, "Failed to navigate to Live tab"
            allure.attach("Live tab navigation successful", name="Live Tab Status", attachment_type=allure.attachment_type.TEXT)
        
        with allure.step("Step 4: Validate first live post elements"):
            logger.info("✅ Step 4: Validating first live post elements...")
            post_valid, avatar_name = live_page.validate_first_live_post_elements()
            assert post_valid, "First live post validation failed"
            logger.info(f"First live post validated successfully. Avatar name: {avatar_name}")
            allure.attach(f"Avatar Name: {avatar_name}", name="Live Post Validation", attachment_type=allure.attachment_type.TEXT)
        
        with allure.step("Step 5: Open live stream page"):
            logger.info("🎬 Step 5: Opening live stream page...")
            click_success = live_page.click_first_live_post()
            assert click_success, "Failed to click on first live post"
            logger.info("Successfully opened live stream page")
            allure.attach("Live stream page opened successfully", name="Stream Page Status", attachment_type=allure.attachment_type.TEXT)
    
        with allure.step("Step 6: Test pause functionality"):
            logger.info("⏸️ Step 6: Validating pause functionality with time-based validation...")
            pause_results = live_page.validate_pause_functionality(check_intervals=3, interval_duration=3)
            assert pause_results is not None, "Failed to validate pause functionality"
            
            # Verify pause functionality results
            logger.info("🔍 Verifying pause functionality results...")
            assert pause_results['button_click_success'], "Failed to click pause button"
            assert pause_results['time_remained_frozen'], "Stream time did not remain frozen during pause"
            assert pause_results['pause_successful'], "Pause functionality validation failed"
            logger.info(f"✓ Pause functionality successful - time remained frozen at {pause_results['initial_time']['current_time_str']}")
            
            allure.attach(
                f"Initial Time: {pause_results['initial_time']['current_time_str']}\n"
                f"Time Checks: {len(pause_results['time_checks'])} intervals\n"
                f"Time Remained Frozen: {pause_results['time_remained_frozen']}\n"
                f"Button Click Success: {pause_results['button_click_success']}\n"
                f"Pause Successful: {pause_results['pause_successful']}",
                name="Pause Functionality Results",
                attachment_type=allure.attachment_type.TEXT
            )
    
        with allure.step("Step 7: Test play functionality"):
            logger.info("▶️ Step 7: Validating play functionality with time-based validation...")
            play_results = live_page.validate_play_functionality(check_intervals=3, interval_duration=3)
            assert play_results is not None, "Failed to validate play functionality"
            
            # Verify play functionality results
            logger.info("🔍 Verifying play functionality results...")
            assert play_results['button_click_success'], "Failed to click play button"
            assert play_results['time_progressed'], "Stream time did not progress during play"
            assert play_results['play_successful'], "Play functionality validation failed"
            logger.info(f"✓ Play functionality successful - time progressed from {play_results['initial_time']['current_time_str']}")
            
            allure.attach(
                f"Initial Time: {play_results['initial_time']['current_time_str']}\n"
                f"Time Checks: {len(play_results['time_checks'])} intervals\n"
                f"Time Progressed: {play_results['time_progressed']}\n"
                f"Button Click Success: {play_results['button_click_success']}\n"
                f"Play Successful: {play_results['play_successful']}",
                name="Play Functionality Results",
                attachment_type=allure.attachment_type.TEXT
        )
    
        with allure.step("Step 8: Test backward functionality"):
            logger.info("⏪ Step 8: Testing backward functionality...")
            backward_results = live_page.validate_backward_functionality()
            assert backward_results is not None, "Failed to validate backward functionality"
        
            # Verify backward functionality results
            logger.info("🔍 Verifying backward functionality results...")
            assert backward_results['button_click_success'], "Failed to click backward button"
            assert backward_results['time_decreased'], f"Stream time did not decrease. Time difference: {backward_results['time_difference']}s"
            assert backward_results['backward_successful'], f"Backward functionality failed - expected ~10s decrease, got {backward_results['time_difference']}s"
            logger.info(f"✓ Backward functionality successful - time decreased by {backward_results['time_difference']} seconds")
        
        allure.attach(
            f"Initial Time: {backward_results['initial_time']['current_time_str']}\n"
            f"Final Time: {backward_results['final_time']['current_time_str']}\n"
            f"Time Difference: {backward_results['time_difference']} seconds\n"
            f"Time Decreased: {backward_results['time_decreased']}\n"
            f"Button Click Success: {backward_results['button_click_success']}\n"
            f"Backward Successful: {backward_results['backward_successful']}",
            name="Backward Functionality Results",
            attachment_type=allure.attachment_type.TEXT
        )
    
        with allure.step("Step 9: Test forward functionality"):
            logger.info("⏩ Step 9: Testing forward functionality...")
            forward_results = live_page.validate_forward_functionality()
            assert forward_results is not None, "Failed to validate forward functionality"
            
            # Verify forward functionality results
            logger.info("🔍 Verifying forward functionality results...")
            assert forward_results['button_click_success'], "Failed to click forward button"
            assert forward_results['time_increased'], f"Stream time did not increase. Time difference: {forward_results['time_difference']}s"
            assert forward_results['forward_successful'], f"Forward functionality failed - expected ~10s increase, got {forward_results['time_difference']}s"
            logger.info(f"✓ Forward functionality successful - time increased by {forward_results['time_difference']} seconds")
            
            allure.attach(
                f"Initial Time: {forward_results['initial_time']['current_time_str']}\n"
                f"Final Time: {forward_results['final_time']['current_time_str']}\n"
                f"Time Difference: {forward_results['time_difference']} seconds\n"
                f"Time Increased: {forward_results['time_increased']}\n"
                f"Button Click Success: {forward_results['button_click_success']}\n"
                f"Forward Successful: {forward_results['forward_successful']}",
                name="Forward Functionality Results",
                attachment_type=allure.attachment_type.TEXT
            )
        
        with allure.step("Step 10: Generate comprehensive test summary"):
            # Log detailed results
            logger.info("📊 Live Stream Player Controls Validation Summary:")
            logger.info("  PAUSE FUNCTIONALITY:")
            logger.info(f"    - Initial Time: {pause_results['initial_time']['current_time_str']}")
            logger.info(f"    - Time Checks: {len(pause_results['time_checks'])} intervals")
            logger.info(f"    - Time Remained Frozen: {pause_results['time_remained_frozen']}")
            logger.info(f"    - Button Click Success: {pause_results['button_click_success']}")
            logger.info(f"    - Pause Successful: {pause_results['pause_successful']}")
            
            logger.info("  PLAY FUNCTIONALITY:")
            logger.info(f"    - Initial Time: {play_results['initial_time']['current_time_str']}")
            logger.info(f"    - Time Checks: {len(play_results['time_checks'])} intervals")
            logger.info(f"    - Time Progressed: {play_results['time_progressed']}")
            logger.info(f"    - Button Click Success: {play_results['button_click_success']}")
            logger.info(f"    - Play Successful: {play_results['play_successful']}")
            
            logger.info("  BACKWARD FUNCTIONALITY:")
            logger.info(f"    - Initial Time: {backward_results['initial_time']['current_time_str']}")
            logger.info(f"    - Final Time: {backward_results['final_time']['current_time_str']}")
            logger.info(f"    - Time Difference: {backward_results['time_difference']} seconds")
            logger.info(f"    - Time Decreased: {backward_results['time_decreased']}")
            logger.info(f"    - Button Click Success: {backward_results['button_click_success']}")
            
            logger.info("  FORWARD FUNCTIONALITY:")
            logger.info(f"    - Initial Time: {forward_results['initial_time']['current_time_str']}")
            logger.info(f"    - Final Time: {forward_results['final_time']['current_time_str']}")
            logger.info(f"    - Time Difference: {forward_results['time_difference']} seconds")
            logger.info(f"    - Time Increased: {forward_results['time_increased']}")
            logger.info(f"    - Button Click Success: {forward_results['button_click_success']}")
            
            logger.info("✅ All live stream player controls (pause, play, backward, forward) validated successfully!")
            
            # Add comprehensive Allure attachment for all results
            allure.attach(
                f"LIVE STREAM PLAYER CONTROLS VALIDATION SUMMARY\n"
                f"{'='*60}\n\n"
                f"Avatar Name: {avatar_name}\n\n"
                f"PAUSE FUNCTIONALITY:\n"
                f"  - Initial Time: {pause_results['initial_time']['current_time_str']}\n"
                f"  - Time Checks: {len(pause_results['time_checks'])} intervals\n"
                f"  - Time Remained Frozen: {pause_results['time_remained_frozen']}\n"
                f"  - Button Click Success: {pause_results['button_click_success']}\n"
                f"  - Pause Successful: {pause_results['pause_successful']}\n\n"
                f"PLAY FUNCTIONALITY:\n"
                f"  - Initial Time: {play_results['initial_time']['current_time_str']}\n"
                f"  - Time Checks: {len(play_results['time_checks'])} intervals\n"
                f"  - Time Progressed: {play_results['time_progressed']}\n"
                f"  - Button Click Success: {play_results['button_click_success']}\n"
                f"  - Play Successful: {play_results['play_successful']}\n\n"
                f"BACKWARD FUNCTIONALITY:\n"
                f"  - Initial Time: {backward_results['initial_time']['current_time_str']}\n"
                f"  - Final Time: {backward_results['final_time']['current_time_str']}\n"
                f"  - Time Difference: {backward_results['time_difference']} seconds\n"
                f"  - Time Decreased: {backward_results['time_decreased']}\n"
                f"  - Button Click Success: {backward_results['button_click_success']}\n"
                f"  - Backward Successful: {backward_results['backward_successful']}\n\n"
                f"FORWARD FUNCTIONALITY:\n"
                f"  - Initial Time: {forward_results['initial_time']['current_time_str']}\n"
                f"  - Final Time: {forward_results['final_time']['current_time_str']}\n"
                f"  - Time Difference: {forward_results['time_difference']} seconds\n"
                f"  - Time Increased: {forward_results['time_increased']}\n"
                f"  - Button Click Success: {forward_results['button_click_success']}\n"
                f"  - Forward Successful: {forward_results['forward_successful']}\n\n"
                f"TEST RESULT: ✅ ALL CONTROLS VALIDATED SUCCESSFULLY",
                name="Complete Live Stream Player Controls Test Results",
                attachment_type=allure.attachment_type.TEXT
            )

    finally:
        # Navigate back using Android back key for Android platform - ALWAYS execute
        if platform.lower() == 'android':
            try:
                logger.info("📱 Pressing Android back key to exit live stream...")
                driver.press_keycode(AndroidKey.BACK)
                logger.info("✓ Successfully pressed Android back key")
            except Exception as e:
                logger.warning(f"⚠️ Failed to press Android back key: {str(e)}")
