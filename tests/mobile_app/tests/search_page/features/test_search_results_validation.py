import pytest
import allure
from tests.mobile_app.pages.home_page import HomePage
from tests.mobile_app.pages.search_page import SearchPage
from tests.mobile_app.utils.attempts import Attempts
from tests.mobile_app.utils.timers import TimeOut


@allure.epic("Smoke Tests")
@allure.feature("Search Module - Feature Tests")
@allure.story("Test Search result Validation")
@pytest.mark.smoke
@pytest.mark.post_login
@pytest.mark.stage_1
@pytest.mark.requires_login
def test_search_results_validation(app_driver, logger, platform):
    driver = app_driver["driver"]
    platform = app_driver["platform"]
    logger = app_driver["logger"]
    """
    Test Case HP_25: Verify search bar returns relevant users and posts
    """

    
    # Initialize BasePage with driver, logger, and platform
    from tests.mobile_app.pages.base_page import BasePage
    BasePage.init_base(driver, logger, platform)
    
    logger.info("🚀 Starting search results validation test...")
    home_page = HomePage()
    search_page = SearchPage()

    home_page.wait_until_visible_with_retry(home_page.home_button,Attempts.THREE,TimeOut.THREE_SECONDS)
    home_page.wait_and_click_element(home_page.home_button)
    
    # Step 2: Search and validate results
    home_page.navigate_to_search_page()
    search_page.search_keyword_with_enter("technology",platform)
    
    # Step 3: Validate search results in available tabs
    tabs = search_page.get_all_search_result_tabs()
    assert len(tabs) > 0, "No search result tabs found"
    
    results_found = 0
    for tab in tabs:
        search_page.click_tab_by_name(tab)
        
        # Use different locators based on tab type
        if "People" in tab:
            # For People tab, look for Follow buttons
            elements = home_page.get_elements(search_page.search_users_results)
            logger.info(f"Tab '{tab}': {len(elements)} user results (Follow buttons)")
        elif "Live" in tab:
            # For Live tab, skip validation as no specific locator exists
            logger.info(f"Tab '{tab}': Skipped - Live content validation not implemented")
            continue
        else:
            # For Top/Latest tabs, use post locators
            elements = home_page.get_elements(home_page.all_posts)
            logger.info(f"Tab '{tab}': {len(elements)} post results")
        
        results_found += len(elements)
    
    assert results_found > 0, "No search results found in any tab"
    logger.info(f"✓ Search validation completed - {results_found} total results found")
    # home_page.wait_and_click_element(home_page.home_button)


