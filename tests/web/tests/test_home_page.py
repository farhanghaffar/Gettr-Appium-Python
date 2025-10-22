import os
import pytest
import allure
from tests.web.page_objects.home_page import HomePage
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


@pytest.mark.core
@allure.feature("Web Home Page Module")
@allure.story("Web Home Page Post Reply")
def test_post_page_reply_popup(driver):
    home_page = HomePage(driver)
    home_page.load_home_page()
    home_page.scroll_down(1000)
    
    post = home_page.get_nth_post(1)
    home_page.reply_to_post(post, "This is a dummy reply to the value.")
    home_page.check_reply_increase(post)

def test_home_page_like_dislike_successfully(driver):
    home_page = HomePage(driver)
    home_page.load_home_page()
    home_page.log("Scrolling down to load more posts")
    home_page.scroll_down(600)

    post = home_page.get_nth_post(3)
    like_btn = home_page.get_like_button_for_post(post)
    home_page.like_post_and_check_increase(like_btn)
    home_page.like_post_and_check_decrease(like_btn)

def test_home_page_repost_successfully(driver):
    home_page = HomePage(driver)
    home_page.load_home_page()
    home_page.log("Scrolling down to load more posts")
    home_page.scroll_down(800)
    
    post = home_page.get_nth_post(4)
    home_page.repost_post_and_check_increase(post)