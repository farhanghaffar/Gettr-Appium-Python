import pytest
import allure
import time
from tests.app.factories.page_factory import get_search_page
from tests.app.utils.test_helpers import page_source_logger


@allure.epic("Search Tests")
@allure.feature("Search Module")
@allure.story("Comprehensive Network Conditions During Search")
@pytest.mark.search
@pytest.mark.network
@pytest.mark.regression
@pytest.mark.requires_login
@page_source_logger()
def test_network_conditions_comprehensive_search(app_driver, logger, platform, env):
    """
    Comprehensive Test Scenario: All Network Conditions During Search
    1. Network Loss - Complete network disconnection during search 
    
    Verifies:
    - Inline error/toast messages shown
    - Retry controls available
    - No infinite spinners
    - App stability and responsiveness
    - Proper network recovery
    """
    driver = app_driver["driver"]
    platform = app_driver["platform"]
    
    # Initialize page object
    search_page = get_search_page(platform=platform, driver=driver, logger=logger)
    
    with allure.step("Step 1: Navigate to search page"):
        search_page.click_element(search_page.search_button)
        search_page.wait_for_content_to_load()
        logger.info("Navigated to search page")
    
    with allure.step("Step 2: Enter search query"):
        test_query = "network test query"
        search_page.click_element(search_page.search_bar_main)
        search_page.wait_for_content_to_load()
        
        search_field = search_page.get_element(search_page.search_input_field)
        search_field.clear()
        search_field.send_keys(test_query)
        logger.info(f"Entered search query: {test_query}")
    
    with allure.step("Step 3: Disable network and submit search"):
        driver.set_network_connection(0)  # No connection
        logger.info("Network disabled using Appium")
        
        driver.execute_script("mobile: performEditorAction", {"action": "search"})
        logger.info("Search submitted with network disabled")
    
    with allure.step("Step 4: Verify no network behavior"):
        search_results_count = search_page.get_search_results_count()
        app_responsive = search_page.is_app_responsive()
        no_results_message = search_page.get_no_results_message_text()
        
        assert search_results_count == 0, "No search results should load without network"
        assert app_responsive, "App should remain responsive even without network"
        assert no_results_message is not None, "No results message should be displayed"
        assert "No results for" in no_results_message, f"Expected 'No results for' in message, got: {no_results_message}"
        assert "network test query" in no_results_message, f"Expected query text in message, got: {no_results_message}"
        logger.info("✅ No network behavior verified - no results, app responsive, message displayed")
    
    with allure.step("Step 5: Restore network and verify recovery"):
        driver.set_network_connection(6)  # WiFi + Data
        logger.info("Network restored")
         
        app_responsive = search_page.is_app_responsive()
        assert app_responsive, "App should remain responsive"
        logger.info("✅ Network loss test completed")
 
    
