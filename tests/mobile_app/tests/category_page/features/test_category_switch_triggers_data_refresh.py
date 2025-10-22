import pytest
import allure
from tests.mobile_app.pages.home_page import HomePage
from tests.mobile_app.utils.timers import TimeOut


@allure.epic("Smoke Tests")
@allure.feature("Category Page Module")
@allure.story("Category Switch Triggers Data Refresh")
@pytest.mark.smoke
@pytest.mark.core
@pytest.mark.post_login
@pytest.mark.stage_1
@pytest.mark.requires_login
def test_category_switch_triggers_data_refresh(app_driver, logger, platform):
    """
    Test Case C_03: Switch category triggers data refresh
    
    Test Steps:
    1. User login process
    2. Navigate to Explore section
    3. Get initial data from first category (All)
    4. Switch to different category (News)
    5. Verify new data is fetched and list updates
    6. Switch to another category (MAGA)
    7. Verify data refresh occurs again
    8. Validate that each category shows different content
    """
    
    driver = app_driver["driver"]
    platform = app_driver["platform"]
    
    # Initialize BasePage with driver, logger, and platform
    from tests.mobile_app.pages.base_page import BasePage
    BasePage.init_base(driver, logger, platform)
    
    logger.info("🚀 Starting category switch data refresh validation test...")
    
    # Handle iOS alert if needed
     
    home_page = HomePage()
    
    # Step 2: Navigate to Explore section and get trending tags
    with allure.step("Step 2: Navigate to Explore section and get trending tags"):
        tag_elements = home_page.navigate_to_explore_and_validate_tags()
        allure.attach(f"Found {len(tag_elements)} categories", name="Categories Count", attachment_type=allure.attachment_type.TEXT)
    
    # Store category data for comparison
    category_data = {}
    
    # Step 3: Capture data from ALL categories (all 5 tabs)
    with allure.step(f"Step 3: Capture data from all {len(tag_elements)} categories"):
        logger.info(f"📊 Testing all {len(tag_elements)} categories for data refresh...")
        
        for i, tag_element in enumerate(tag_elements):
            current_category = home_page.get_tag_name_from_element(tag_element)
            logger.info(f"🔄 Capturing data from '{current_category}' category ({i+1}/{len(tag_elements)})...")
            
            # Add delay between category switches to allow proper data loading
            if i > 0:  # Don't wait before first category
                logger.info(f"⏱️ Waiting 2 seconds before switching to {current_category}...")
                home_page.wait_for_content_to_load(TimeOut.TWO_SECONDS)
            
            # Capture data from current category using home_page method
            category_data[current_category] = home_page.capture_category_data_for_refresh_test(tag_element, current_category, driver)
            
            # Validate that we actually captured meaningful data
            captured_posts = len(category_data[current_category].get('posts_data', []))
            if captured_posts == 0:
                logger.warning(f"⚠️ No posts captured for {current_category} - retrying...")
                # Retry once with longer wait
                home_page.wait_for_content_to_load(TimeOut.THREE_SECONDS)
                category_data[current_category] = home_page.capture_category_data_for_refresh_test(tag_element, current_category, driver)
    
    # Step 4 & 5: Validate data differences between all categories
    with allure.step("Step 4: Validate data differences between all categories"):
        home_page.validate_all_categories_data_refresh(category_data)
    
    logger.info("✓ Category switch data refresh validation completed successfully")
    home_page.click_element(home_page.home_button)


