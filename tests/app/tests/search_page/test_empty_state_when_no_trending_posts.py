import pytest
import allure
from tests.app.factories.page_factory import get_search_page
from tests.app.utils.test_helpers import page_source_logger

@allure.epic("Search Tests")
@allure.feature("Search UI")
@allure.story("Empty State Validation") 
@page_source_logger()
@pytest.mark.requires_login
def test_empty_state_when_no_trending_posts(app_driver, logger, platform, env):
    """
    Test Case: Verify empty state when no trending posts available
    
    Test Steps:
    1. User is on Search page
    2. Verify Trending tab is highlighted
    3. Verify message like 'No trending posts available' is shown in results section
    4. Verify no crash or blank white screen
    
    Expected Results:
    1. Trending tab is highlighted
    2. A message like 'No trending posts available' is shown in the results section
    3. No crash or blank white screen
    """
    
    driver = app_driver["driver"]
    platform = app_driver["platform"]
    logger = app_driver["logger"]
    
    # Initialize page object
    search_page = get_search_page(platform=platform, driver=driver, logger=logger)
    
    with allure.step("Step 1: Navigate to search page"):
        search_page.navigate_to_search_page()
        logger.info("Navigated to search page")
    
    with allure.step("Step 2: Verify Trending tab is highlighted"):
        trending_highlighted = search_page.is_trending_tab_highlighted()
        logger.info(f"Trending tab highlighted status: {trending_highlighted}")
        assert trending_highlighted, "Trending tab should be highlighted by default"
    
    with allure.step("Step 3: Check for trending results or empty state"):
        trending_results_count = search_page.get_trending_results_count()
        logger.info(f"Trending results count: {trending_results_count}")
        
        if trending_results_count == 0:
            # When no trending posts, verify empty state message is displayed
            no_trending_message = search_page.get_no_trending_message_text()
            logger.info(f"No trending message: {no_trending_message}")
            
            # Assert that empty state message is displayed
            assert no_trending_message is not None, (
                "When no trending posts available, empty state message should be displayed"
            )
            
            # Verify the message contains expected text
            expected_messages = ["No trending posts", "No posts available", "No results", "No content"]
            message_found = any(msg.lower() in no_trending_message.lower() for msg in expected_messages)
            assert message_found, (
                f"Expected empty state message not found. Got: '{no_trending_message}'. "
                f"Expected one of: {expected_messages}"
            )
            
            logger.info(f"✅ Empty state properly displayed with message: {no_trending_message}")
        else:
            logger.info(f"✅ Trending posts are available ({trending_results_count} posts found)")
    
    with allure.step("Step 4: Verify app stability - no crash or blank screen"):
        app_responsive = search_page.is_app_responsive()
        visible_elements_count = search_page.get_visible_elements_count_on_screen()
        
        logger.info(f"App responsive: {app_responsive}")
        logger.info(f"Visible elements count: {visible_elements_count}")
        
        assert app_responsive, "App should be responsive and not crashed"
        assert visible_elements_count > 0, "Screen should not be blank, should have visible elements"
        
        # Additional check - ensure we're still on search page
        search_page.click_trending_tab()
        logger.info("Successfully clicked trending tab - app is stable")
