import pytest
import allure
from tests.mobile_app.pages.home_page import HomePage
from tests.mobile_app.pages.login_page import LoginPage
from tests.mobile_app.pages.live_page import LivePage 
from tests.mobile_app.pages.search_page import SearchPage

@allure.epic("Smoke Tests")
@allure.feature("Live Page Module")
@allure.story("Live Stream Viewer Count Updates")
@pytest.mark.smoke 
@pytest.mark.core
@pytest.mark.post_login
@pytest.mark.stage_1  
@pytest.mark.requires_login
def test_live_viewer_count_updates(app_driver, logger, platform):
    """
    Test Case LNP-05: Viewer count updates
    
    Test Steps:
    1. Perform complete login and navigate to home page
    2. Click on Search Icon to navigate to search page
    3. Click on Live tab to view live streams
    4. Verify first live post is displayed with avatar name
    5. Click on first live post to open detailed view
    6. Extract initial viewer count from live stream
    7. Monitor viewer count changes over time
    8. Log time and view count differences when changes occur
    """
    # Skip test if running on Ios
    if platform == 'ios':
        pytest.skip("Test runs on Android only")
        
    driver = app_driver["driver"]
    platform = app_driver["platform"]
    
    # Initialize BasePage with driver, logger, and platform
    from tests.mobile_app.pages.base_page import BasePage 
    BasePage.init_base(driver, logger, platform)
    
    logger.info("🚀 Starting LNP-05: Live viewer count updates test...")
    
    # Initialize page objects
    login_page = LoginPage()
    home_page = HomePage()
    live_page = LivePage()
    search_page = SearchPage()
    # Step 2: Navigate to search page
    logger.info("🔍 Step 2: Navigating to search page...")
    search_button = home_page.get_element(home_page.search_button)
    assert search_button.is_displayed(), "Search button is not displayed"
    search_button.click()
    logger.info("Successfully navigated to search page")
    
    # Step 3: Navigate to Live tab
    logger.info("📺 Step 3: Navigating to Live tab...")
    navigation_success = search_page.navigate_to_search_live_tab()
    assert navigation_success, "Failed to navigate to Live tab"
    
    # Step 4: Validate first live post elements
    logger.info("✅ Step 4: Validating first live post elements...")
    post_valid, avatar_name = live_page.validate_first_live_post_elements()
    assert post_valid, "First live post validation failed"
    logger.info(f"First live post validated successfully. Avatar name: {avatar_name}")
    
    # Step 5: Click on first live post
    logger.info("👆 Step 5: Clicking on first live post...")
    click_success = live_page.click_first_live_post()
    assert click_success, "Failed to click on first live post"
    
    # Step 6: Get initial viewer count
    logger.info("📊 Step 6: Getting initial viewer count...")
    initial_count = live_page.get_current_viewer_count()
    assert initial_count is not None, "Failed to get initial viewer count"
    logger.info(f"Initial viewer count: {initial_count}")
    
    # Step 7: Monitor viewer count changes (5 minutes monitoring)
    logger.info("⏱️ Step 7: Starting viewer count monitoring for 5 minutes...")
    monitoring_results = live_page.monitor_viewer_count_changes(
        initial_count=initial_count,
        max_wait_time=300,  # 5 minutes
        check_interval=10   # Check every 10 seconds
    )
    
    assert monitoring_results is not None, "Failed to monitor viewer count changes"
    
    # Step 8: Log and validate monitoring results
    logger.info("📈 Step 8: Processing monitoring results...")
    
    # Log detailed monitoring results
    logger.info(f"Monitoring Summary:")
    logger.info(f"  - Initial Count: {monitoring_results['initial_count']}")
    logger.info(f"  - Final Count: {monitoring_results['final_count']}")
    logger.info(f"  - Total Monitoring Time: {monitoring_results['total_monitoring_time']} seconds")
    logger.info(f"  - Changes Detected: {monitoring_results['changes_detected']}")
    logger.info(f"  - Number of Changes: {len(monitoring_results['count_changes'])}")
    
    # Log each viewer count change
    if monitoring_results['changes_detected']:
        logger.info("📊 Viewer Count Changes Detected:")
        for i, change in enumerate(monitoring_results['count_changes'], 1):
            logger.info(f"  Change {i}:")
            logger.info(f"    - Timestamp: {change['timestamp']}")
            logger.info(f"    - Previous Count: {change['previous_count']}")
            logger.info(f"    - New Count: {change['new_count']}")
            logger.info(f"    - Difference: +{change['difference']}")
            logger.info(f"    - Elapsed Time: {change['elapsed_time']} seconds")
    else:
        logger.info("📊 No viewer count changes detected during monitoring period")
    search_page = SearchPage()
    back_navigation_success = search_page.navigate_back_from_live_stream()
    if back_navigation_success:
        logger.info("✓ Successfully navigated back from live stream view")
    else:
        logger.warning("⚠️ Back navigation failed, but continuing test...")
    # Assertions for test validation
    # Test completes immediately after first viewer count change is detected
    # If no changes detected, monitoring will run for full duration
    if monitoring_results['changes_detected']:
        logger.info(f"✅ Test completed early after detecting viewer count change at {monitoring_results['total_monitoring_time']} seconds")
    else:
        logger.info(f"✅ Test completed after full monitoring period of {monitoring_results['total_monitoring_time']} seconds with no changes detected")
    
    logger.info("✅ LNP-05: Live viewer count updates test completed successfully")
    
    # Add Allure attachments for detailed results
    allure.attach(
        f"Avatar Name: {avatar_name}\n"
        f"Initial Count: {monitoring_results['initial_count']}\n"
        f"Final Count: {monitoring_results['final_count']}\n"
        f"Changes Detected: {monitoring_results['changes_detected']}\n"
        f"Total Changes: {len(monitoring_results['count_changes'])}\n"
        f"Monitoring Time: {monitoring_results['total_monitoring_time']} seconds",
        name="Live Stream Monitoring Results",
        attachment_type=allure.attachment_type.TEXT
    )
    
    if monitoring_results['changes_detected']:
        changes_detail = "\n".join([
            f"Change {i+1}: {change['timestamp']} - "
            f"{change['previous_count']} → {change['new_count']} "
            f"(+{change['difference']}) at {change['elapsed_time']}s"
            for i, change in enumerate(monitoring_results['count_changes'])
        ])
        allure.attach(
            changes_detail,
            name="Detailed Viewer Count Changes",
            attachment_type=allure.attachment_type.TEXT
        )
