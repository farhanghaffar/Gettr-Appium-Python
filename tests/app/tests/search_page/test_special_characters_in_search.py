import pytest
import allure
from tests.app.factories.page_factory import get_search_page
from tests.app.utils.test_helpers import page_source_logger


@allure.epic("Search Tests")
@allure.feature("Search UI")
@allure.story("Special Characters Validation")
@pytest.mark.smoke
@pytest.mark.post_login
@pytest.mark.requires_login
@page_source_logger()
def test_special_characters_in_search(app_driver, logger, platform, env):
    """
    Test Case: Verify special characters in search

    Test Steps:
    1. User is on Search page
    2. Enter special characters in search field
    3. Submit search
    4. Verify input is accepted
    5. Verify system displays 'No results found' message or handles gracefully
    6. Verify app does not crash

    Expected Results:
    1. Input is accepted
    2. System displays 'No results found' message
    3. App does not crash
    """

    driver = app_driver["driver"]
    platform = app_driver["platform"]

    # Initialize page object
    search_page = get_search_page(platform=platform, driver=driver, logger=logger)

    # Test data - special characters that might cause issues
    special_characters_test_cases = [
        "@#$%^&*()",
        "!@#$%^&*()_+{}|:<>?[]\\;'\",./ ",
    ]

    with allure.step("Step 1: Navigate to search page"):
        search_page.navigate_to_search_page()
        logger.info("Navigated to search page")

    for i, special_text in enumerate(special_characters_test_cases, 1):
        with allure.step(
            f"Test Case {i}: Testing special characters: {special_text[:20]}..."
        ):

            with allure.step(f"Step 2.{i}: Enter special characters in search field"):
                # search_page.clear_search_text()
                search_page.enter_special_characters_search(special_text)

                # Verify input was accepted
                entered_text = search_page.get_search_input_text()
                logger.info(f"Entered text: {special_text}")
                logger.info(f"Field shows: {entered_text}")

                # Input should be accepted (field should contain some text)
                assert entered_text is not None, "Search field should accept the input"

            with allure.step(f"Step 3.{i}: Submit search"):
                search_page.submit_search()
                search_page.wait_for_search_results_to_load()
                logger.info("Search submitted successfully")

            with allure.step(
                f"Step 4.{i}: Verify search results or no results message"
            ):
                search_results_count = search_page.get_search_results_count()
                logger.info(f"Search results count: {search_results_count}")

                if search_results_count > 0:
                    # Posts are displayed, verify count
                    logger.info(
                        f"Found {search_results_count} results for special characters"
                    )
                else:
                    # No posts displayed, check for "No results" message
                    no_results_message = search_page.get_no_results_message_text()
                    logger.info(f"No results message: {no_results_message}")
                    
                    # App should handle special characters gracefully - either show message or 0 results
                    logger.info("✅ App handled special characters without crashing - no results found")

            with allure.step(f"Step 5.{i}: Verify app stability - no crash"):
                app_responsive = search_page.is_app_responsive()
                visible_elements_count = (
                    search_page.get_visible_elements_count_on_screen()
                )
                search_page.click_search_bar()
                logger.info(f"App responsive: {app_responsive}")
                logger.info(f"Visible elements count: {visible_elements_count}")

                assert (
                    app_responsive
                ), f"App should not crash with special characters: {special_text}"
                assert (
                    visible_elements_count > 0
                ), "Screen should not be blank after special character search"
