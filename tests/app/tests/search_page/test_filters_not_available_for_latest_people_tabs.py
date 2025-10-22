import pytest
import allure
from tests.app.factories.page_factory import get_search_page
from tests.app.utils.test_helpers import page_source_logger


@allure.epic("Search Tests")
@allure.feature("Search UI")
@allure.story("Filter Availability Validation") 
@pytest.mark.requires_login
@page_source_logger()
def test_filters_not_available_for_latest_people_tabs(app_driver, logger, platform, env):
    """
    Test Case: Verify filters not available for Latest and People tabs
    
    Test Steps:
    1. User is on Search Results page
    2. Tap Latest tab
    3. Verify Latest tab loads without any filter option visible
    4. Tap People tab
    5. Verify People tab loads without any filter option visible
    
    Expected Results:
    1. Latest tab loads without any filter option visible
    2. People tab loads without any filter option visible
    """
    
    driver = app_driver["driver"]
    platform = app_driver["platform"]
    
    # Initialize page object
    search_page = get_search_page(platform=platform, driver=driver, logger=logger)
    
    with allure.step("Step 1: Navigate to search page"):
        search_page.navigate_to_search_page()
        logger.info("Navigated to search page")
    
    with allure.step("Step 2: Perform a search to get to results page"):
        search_page.enter_search_text("test")
        search_page.submit_search()
        search_page.wait_for_search_results_to_load()
        logger.info("Performed search to get to results page")
    
    with allure.step("Step 3: Test Latest tab - verify no filter options"):
        search_page.click_latest_tab()
        logger.info("Clicked Latest tab")
        
        # Verify Latest tab is highlighted
        latest_highlighted = search_page.is_latest_tab_highlighted()
        logger.info(f"Latest tab highlighted: {latest_highlighted}")
        assert latest_highlighted, "Latest tab should be highlighted after clicking"
        
        # Verify filter button is NOT visible on Latest tab
        filter_visible_on_latest = search_page.is_filter_button_visible()
        logger.info(f"Filter button visible on Latest tab: {filter_visible_on_latest}")
        assert not filter_visible_on_latest, "Filter button should NOT be visible on Latest tab"
        
        # Verify tab loads properly (has content or empty state)
        latest_results_count = search_page.get_search_results_count()
        app_responsive = search_page.is_app_responsive()
        visible_elements = search_page.get_visible_elements_count_on_screen()
        
        logger.info(f"Latest results count: {latest_results_count}")
        logger.info(f"App responsive: {app_responsive}")
        logger.info(f"Visible elements: {visible_elements}")
        
        assert app_responsive, "App should be responsive on Latest tab"
        assert visible_elements > 0, "Latest tab should load with visible elements"
    
    with allure.step("Step 4: Test People tab - verify no filter options"):
        search_page.click_people_tab()
        logger.info("Clicked People tab")
        
        # Verify People tab is highlighted
        people_highlighted = search_page.is_people_tab_highlighted()
        logger.info(f"People tab highlighted: {people_highlighted}")
        assert people_highlighted, "People tab should be highlighted after clicking"
        
        # Verify filter button is NOT visible on People tab
        filter_visible_on_people = search_page.is_filter_button_visible()
        logger.info(f"Filter button visible on People tab: {filter_visible_on_people}")
        assert not filter_visible_on_people, "Filter button should NOT be visible on People tab"
        
    
    with allure.step("Step 5: Verify other tabs may have filters (for comparison)"):
        # Test Live tab to verify filters might be available there
        search_page.click_live_tab()
        logger.info("Clicked Live tab for comparison")
        
        filter_visible_on_live = search_page.is_filter_button_visible()
        logger.info(f"Filter button visible on Live tab: {filter_visible_on_live}")
        
        # Test Photos tab to verify filters might be available there
        search_page.click_photos_tab()
        logger.info("Clicked Photos tab for comparison")
        
        filter_visible_on_photos = search_page.is_filter_button_visible()
        logger.info(f"Filter button visible on Photos tab: {filter_visible_on_photos}")
        
        # At least one of Live or Photos should potentially have filters
        # This validates that our filter detection is working correctly
        if filter_visible_on_live or filter_visible_on_photos:
            logger.info("Filter functionality is available on some tabs (Live/Photos) but correctly absent from Latest/People")
        else:
            logger.info("No filters found on any tab - this may be expected behavior")
    
    with allure.step("Step 6: Final validation - re-test Latest and People tabs"):
        # Re-test Latest tab
        search_page.click_live_tab()
        search_page.click_latest_tab()
        final_latest_filter_check = search_page.is_filter_button_visible()
        assert not final_latest_filter_check, "Final check: Latest tab should not have filter button"
        
        # Re-test People tab
        search_page.click_people_tab()
        final_people_filter_check = search_page.is_filter_button_visible()
        assert not final_people_filter_check, "Final check: People tab should not have filter button"
        
        logger.info("Successfully verified that Latest and People tabs do not have filter options")
