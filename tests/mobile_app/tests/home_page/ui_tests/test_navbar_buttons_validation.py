import pytest
import allure
from tests.mobile_app.pages.home_page import HomePage
from tests.mobile_app.pages.base_page import BasePage

@allure.epic("Smoke Tests")
@allure.feature("Home Page - UI Tests")
@allure.story("Navbar Buttons Validation")
@pytest.mark.session_3
@pytest.mark.smoke
@pytest.mark.core
@pytest.mark.post_login
@pytest.mark.stage_1
@pytest.mark.requires_login
@pytest.mark.ui
def test_navbar_buttons_validation(app_driver, logger, platform):
    """
    Test Case HP_13: Verify that the navbar action buttons are working
    
    Prerequisites:
    - User is at the home page
    
    Test Steps:
    1. Click on search option and observe the response (navigate to trending page, verify Live and People tabs)
    2. Click on live option and observe the response (verify Live tab, All tab, child tabs, Livestreams for you)
    3. Click on vision option and observe the response (verify Explore, Following, share, Follow buttons)
    4. Click on gcoin option and observe the response (verify Activate Your GETTR Points, Get Started button)
    5. Click on home option and observe the response (return to home page)
    
    """
    
    driver = app_driver["driver"]
    platform = app_driver["platform"]
    BasePage.init_base(driver, logger, platform)
    logger.info("🚀 Starting HP_13: Navbar buttons validation test...")

    with allure.step("Step 1: Initialize page objects"):
        home_page = HomePage()
        home_page.wait_until_visible_with_retry(home_page.home_button, 5)
        home_page.wait_and_click_element(home_page.home_button)

    with allure.step("Step 2: Perform complete navbar validation workflow"):
        with allure.step("Execute complete navbar buttons validation workflow"):
            results = home_page.perform_complete_navbar_validation_workflow()

    with allure.step("Step 3: Validate all navbar buttons were tested successfully"):
        assert results['all_validations_successful'], f"Navbar validation workflow failed: {results.get('error', 'Unknown error')}"

        expected_buttons = ['search', 'live', 'vision', 'gcoin', 'home']
        tested_buttons = results['navbar_buttons_tested']

        for button in expected_buttons:
            assert button in tested_buttons, f"Navbar button '{button}' was not tested"

        logger.info(f"✅ All {len(expected_buttons)} navbar buttons tested successfully")

    with allure.step("Step 4: Validate specific navigation results"):
        navigation_results = results['navigation_results']

        with allure.step("Validate search navigation"):
            assert navigation_results['search'] == True, "Search page navigation failed"
            logger.info("✅ Search page navigation validation passed")

        with allure.step("Validate live navigation with updated elements"):
            live_result = navigation_results['live']
            assert live_result['side_menu_button'] == True, "Side menu button validation failed"
            assert live_result['live_tab'] == True, "Live tab validation failed"
            assert live_result['search_icon'] == True, "Search icon validation failed"
            logger.info(f"✅ Live page navigation validation passed - Creator labels: {live_result['creator_labels_count']}")

        with allure.step("Validate vision navigation"):
            assert navigation_results['vision'] == True, "Vision page navigation failed"
            logger.info("✅ Vision page navigation validation passed")

        with allure.step("Validate gcoin navigation"):
            assert navigation_results['gcoin'] == True, "GCoin page navigation failed"
            logger.info("✅ GCoin page navigation validation passed")

        with allure.step("Validate home navigation"):
            assert navigation_results['home'] == True, "Home page navigation failed"
            logger.info("✅ Home page navigation validation passed")

    with allure.step("Step 5: Log final test results"):
        logger.info("=" * 60)
        logger.info("🎉 HP_13 TEST COMPLETED SUCCESSFULLY!")
        logger.info("=" * 60)
        logger.info(f"✅ All navbar buttons validated: {', '.join(tested_buttons)}")
        logger.info(f"📱 Navigation Results Summary:")
        logger.info(f"  🔍 Search: Trending page with Live and People tabs")
        logger.info(f"  📺 Live: Live page with side menu, Live tab, search icon, creator labels")
        logger.info(f"  👁 Vision: Vision page with Explore, Following, Share, Follow")
        logger.info(f"  💰 GCoin: GCoin page with activation elements")
        logger.info(f"  🏠 Home: Successfully returned to home page")
        logger.info("=" * 60)

    with allure.step("Attach results to Allure report"):
        allure.attach(
            str(results),
            name="Navbar Buttons Validation Results",
            attachment_type=allure.attachment_type.JSON
        )

    with allure.step("✅ HP_13: Navbar buttons validation completed successfully"):
        logger.info("✅ HP_13: Navbar buttons validation completed successfully")
        home_page.wait_and_click_element(home_page.home_button)
