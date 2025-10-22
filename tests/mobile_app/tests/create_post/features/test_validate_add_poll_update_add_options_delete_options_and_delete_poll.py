import os
import pytest

from tests.mobile_app.pages.base_page import BasePage
from tests.mobile_app.pages.create_post import CreatePost
from tests.mobile_app.pages.posts_page import Posts
from tests.mobile_app.pages.profile_page import ProfilePage
from tests.mobile_app.pages.side_bar_menu_page import SideBarMenu
from tests.mobile_app.utils.attempts import Attempts
from tests.mobile_app.utils.constants import OPTION_2, OPTION_1, TIMESTAMP, POLL_QUESTION
from tests.mobile_app.utils.messages import SUCCESSFULLY_DELETED, DELETED_POST
from tests.mobile_app.utils.timers import TimeOut


@pytest.mark.stage_1
@pytest.mark.requires_login
def test_verify_poll_add_another_options_and_delete_options_successfully(app_driver, logger, platform):
    driver = app_driver["driver"]
    platform = app_driver["platform"]
    logger = app_driver["logger"]
    BasePage.init_base(driver, logger, platform)
    create_post = CreatePost()
    create_post.wait_until_visible_with_retry(create_post.home_button, Attempts.FIVE,TimeOut.THREE_SECONDS)
    create_post.wait_and_click_element(create_post.home_button)
    create_post.click_element(create_post.home_create_post_button)
    create_post.click_element(create_post.create_post_option)
    create_post.wait_for_content_to_load(TimeOut.THREE_SECONDS)
    username = os.getenv("USERNAME")
    if "alex" in username:
        if platform == "ios":
            create_post.click_element(create_post.polls_option_with_video_generator)
        else:
            create_post.click_element(create_post.create_polls_in_psot)
    else:
        create_post.click_element(create_post.create_polls_in_psot)
    logger.info(" ✅Clicked on Polls successfully")
    create_post.wait_for_content_to_load(TimeOut.TWO_SECONDS)

    # Verify fields
    assert create_post.get_element(create_post.ask_a_question).is_displayed()
    assert create_post.get_element(create_post.option_1_tab).is_displayed()
    assert create_post.get_element(create_post.option_2_tab).is_displayed()
    add_other_option = create_post.get_element(create_post.add_another_option)
    add_other_option.is_displayed()
    assert create_post.get_element(create_post.poll_length).is_displayed()
    logger.info(" ✅Poll UI fields displayed successfully")

    logger.info("Validating add another option and delete options")
    # create_post.swipe_up(end_y=Gestures.END_Y_HIGH)
    create_post.wait_and_click_element(create_post.add_another_option)
    logger.info("clicked on add another option")

    logger.info("Verifying another option added")
    assert create_post.get_element(create_post.option_3_tab).is_displayed()

    logger.info("✅another filed added successfully")
    create_post.wait_and_click_element(create_post.add_another_option)
    logger.info(" ✅clicked on add another option")
    assert create_post.get_element(create_post.option_4_tab).is_displayed()
    logger.info("✅second filed added successfully")

    logger.info("Deleting the added options")
    create_post.is_element_displayed(create_post.delete_added_options)
    logger.info("✅first delete option visible successfully")
    create_post.wait_and_click_element(create_post.delete_added_options)
    logger.info("✅clicked on first delete option successfully")

    create_post.is_element_displayed(create_post.delete_added_options)
    logger.info("✅second delete option visible successfully")
    create_post.wait_and_click_element(create_post.delete_added_options)
    create_post.click_element(create_post.cancel_button)
    create_post.click_element(create_post.delete_button)
    create_post.click_element(create_post.home_button)
    logger.info("✅clicked on second delete option successfully")

@pytest.mark.stage_1
@pytest.mark.requires_login
def test_create_pool_and_then_verify_it_then_delete_poll(app_driver,logger,platform):
    driver = app_driver["driver"]
    platform = app_driver["platform"]
    logger = app_driver["logger"]
    if platform=="android":
        pytest.skip("Skipping test for Android")
    create_post = CreatePost()
    logger.info("✅adding pool question and options")
    # Enter values
    create_post.click_element(create_post.home_create_post_button)
    create_post.click_element(create_post.create_post_option)
    create_post.wait_for_content_to_load(TimeOut.THREE_SECONDS)
    username = os.getenv("EMAIL_USER")
    if "alex" in username:
        create_post.click_element(create_post.polls_option_with_video_generator)
    else:
        create_post.click_element(create_post.polls)
    logger.info(" ✅Clicked on Polls successfully")
    create_post.wait_for_content_to_load(TimeOut.TWO_SECONDS)
    # create_post.swipe_down(end_y=Gestures.END_Y_HIGH)
    post_content = POLL_QUESTION.format(TIMESTAMP)
    create_post.set_element_text(create_post.ask_a_question, post_content)
    create_post.wait_for_content_to_load(3)
    res = create_post.get_elements(create_post.option_1_tab)
    logger.info(f"printed value {res}")
    res[-2].click()
    create_post.wait_for_content_to_load(3)
    create_post.clear_and_set_text(create_post.option_1_tab, OPTION_1)
    # create_post.click_element(create_post.option_2_tab)
    create_post.set_element_text(create_post.option_2_tab, OPTION_2)
    logger.info(f" ✅ Entered poll values: Question='{post_content}', Option 1='{OPTION_1}', Option 2='{OPTION_2}'")
    
    # Post question
    create_post.click_element(create_post.post_button)
    logger.info("✅ Posted the poll question")

    create_post.wait_until_visible_with_retry(create_post.pop_up_locator_for_create_post, Attempts.FIVE,TimeOut.THREE_SECONDS)
    create_post.wait_until_invisible_with_retry(create_post.pop_up_locator_for_create_post, TimeOut.THREE_SECONDS)

    # Verify on profile
    side_bar_menu_page = SideBarMenu()
    side_bar_menu_page.click_element(side_bar_menu_page.profile_icon)
    side_bar_menu_page.click_element(side_bar_menu_page.profile_tab)

    posts_page = Posts()
    pool_question_locator = posts_page.latest_post(post_content)
    assert create_post.is_element_displayed(pool_question_locator)
    logger.info(" ✅ Poll question displayed on profile page")
    posts_page.click_element(posts_page.menu)
    posts_page.click_element(posts_page.delete_post)
    posts_page.click_element(posts_page.confirm_delete)
    profile_page = ProfilePage()
    text = profile_page.fetch_post_popup_text(platform, posts_page.deleted_post)
    profile_page.click_element(posts_page.home_button)
    assert text == SUCCESSFULLY_DELETED
    side_bar_menu_page.click_element(side_bar_menu_page.profile_icon)
    side_bar_menu_page.click_element(side_bar_menu_page.profile_tab)
    is_visible = posts_page.is_element_visible(pool_question_locator)
    assert not is_visible, DELETED_POST
    create_post.wait_and_click_element(create_post.home_button)



