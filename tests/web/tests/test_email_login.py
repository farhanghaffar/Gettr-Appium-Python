import pytest
import allure
from tests.web.page_objects.login_page import LoginPage


@pytest.mark.core
@pytest.mark.login
@allure.feature("Web Login Module")
@allure.story("Web Successful Login")
def test_login_flow_with_correct_credentials_completes_successfully(driver):
    login_page = LoginPage(driver)
    login_page.open_login_page()
    login_page.log("Page loaded successfully")

    login_page.check_login_button_text()
    login_page.click_login_button()
    login_page.log("Clicked on the login button")

    login_page.wait_for_login_page()
    login_page.click_login_with_password()

    login_page.get_email_input()
    login_page.enter_user_email(login_page.username)
    login_page.enter_user_password(login_page.password)
    login_page.click_final_login_button()

    login_page.assert_home_page_loaded()
