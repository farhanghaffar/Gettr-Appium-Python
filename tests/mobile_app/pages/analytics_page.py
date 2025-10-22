from tests.mobile_app.pages.messages_page import Messages
from tests.mobile_app.utils.locators import Locators
from tests.mobile_app.utils.look_up import LookBy
import time

class Analytics(Messages):
    @property
    def analytics_heading(self):
        return Locators('//XCUIElementTypeOther[contains(@name,"Analytics")]',LookBy.XPATH) if self.is_ios else Locators('//android.view.View[contains(@content-desc, "Analytics")]',LookBy.XPATH)

    @property
    def analytics_info(self):
        return Locators("//XCUIElementTypeImage[2]", LookBy.XPATH) if self.is_ios else Locators("//android.widget.ImageView[2]", LookBy.XPATH)

    @property
    def analytics_data_updated_daily(self):
        return Locators("Analytics data is updated daily.", LookBy.ACCESSIBILITY_ID) if self.is_ios else Locators("Analytics data is updated daily.", LookBy.ACCESSIBILITY_ID)

    @property
    def ok_button(self):
        return Locators("OK", LookBy.ACCESSIBILITY_ID) if self.is_ios else Locators("OK", LookBy.ACCESSIBILITY_ID)

    @property
    def last_7_days_heading(self):
        return Locators("Last 7 days", LookBy.ACCESSIBILITY_ID) if self.is_ios else Locators("Last 7 days", LookBy.ACCESSIBILITY_ID)

    @property
    def custom_heading(self):
        return Locators("Custom", LookBy.ACCESSIBILITY_ID) if self.is_ios else Locators("Custom",LookBy.ACCESSIBILITY_ID)

    @property
    def yesterday_heading(self):
        return Locators("Yesterday", LookBy.ACCESSIBILITY_ID) if self.is_ios else Locators("Yesterday",LookBy.ACCESSIBILITY_ID)

    @property
    def yesterday_data_unavailable(self):
        return Locators("Yesterday data unavailable ", LookBy.ACCESSIBILITY_ID) if self.is_ios else Locators("Yesterday data unavailable ",LookBy.ACCESSIBILITY_ID)

    @property
    def last_month_data_unavailable(self):
        return Locators("Last month data unavailable ", LookBy.ACCESSIBILITY_ID) if self.is_ios else Locators("Last month data unavailable ", LookBy.ACCESSIBILITY_ID)

    @property
    def last_month_heading(self):
        return Locators("Last month", LookBy.ACCESSIBILITY_ID) if self.is_ios else Locators("Last month", LookBy.ACCESSIBILITY_ID)

    @property
    def this_month_heading(self):
        return Locators("This month", LookBy.ACCESSIBILITY_ID) if self.is_ios else Locators("This month",LookBy.ACCESSIBILITY_ID)

    @property
    def last_30_days_heading(self):
        return Locators("Last 30 days", LookBy.ACCESSIBILITY_ID) if self.is_ios else Locators("Last 30 days",LookBy.ACCESSIBILITY_ID)

    @property
    def overview(self):
        return Locators('//XCUIElementTypeStaticText[contains(@name,"Overview")]', LookBy.XPATH) if self.is_ios else Locators('//android.view.View[contains(@content-desc, "Overview")]', LookBy.XPATH)

    @property
    def impressions(self):
        return Locators('//XCUIElementTypeImage[contains(@name,"Impressions")]',LookBy.XPATH) if self.is_ios else Locators('//android.widget.ImageView[contains(@content-desc, "Impressions")]', LookBy.XPATH)

    @property
    def new_followers(self):
        return Locators('//XCUIElementTypeImage[contains(@name,"New followers")]',LookBy.XPATH) if self.is_ios else Locators('//android.widget.ImageView[contains(@content-desc, "New followers")]', LookBy.XPATH)

    @property
    def mentions(self):
        return Locators('//XCUIElementTypeImage[contains(@name,"Mentions")]',LookBy.XPATH) if self.is_ios else Locators('//android.widget.ImageView[contains(@content-desc, "Mentions")]',LookBy.XPATH)

    @property
    def profile_views(self):
        return Locators('//XCUIElementTypeImage[contains(@name,"Profile views")]',LookBy.XPATH) if self.is_ios else Locators('//android.widget.ImageView[contains(@content-desc, "Profile views")]', LookBy.XPATH)

    @property
    def posts(self):
        return Locators('//XCUIElementTypeImage[contains(@name,"Posts")]', LookBy.XPATH) if self.is_ios else Locators('//android.widget.ImageView[contains(@content-desc, "Posts")]', LookBy.XPATH)

    @property
    def top_post(self):
        return Locators('//XCUIElementTypeImage[contains(@name, "Top post")]', LookBy.XPATH) if self.is_ios else Locators('//android.widget.ImageView[contains(@content-desc, "Top post")]', LookBy.XPATH)

    @property
    def time_range_heading(self):
        return Locators("Time Range", LookBy.ACCESSIBILITY_ID) if self.is_ios else Locators("Time Range",LookBy.ACCESSIBILITY_ID)

    @property
    def apply_button(self):
        return Locators('id_primary_button\nApply', LookBy.ACCESSIBILITY_ID) if self.is_ios else Locators("Apply, id_primary_button\nApply", LookBy.ACCESSIBILITY_ID)

    def scroll_to_bottom(self, start_y=0.7, end_y=0.3, swipes=3):
        """
        Scroll to the bottom of the screen
        """
        for _ in range(swipes):
            self.swipe_up(start_y=start_y, end_y=end_y)
        return True

    def scroll_to_top(self, swipes=3):
        """
        Scroll to the top of the screen
        """
        for _ in range(swipes):
            self.swipe_down()
        return True

    def swipe_up(self, start_y=0.7, end_y=0.3, duration=500):
        """
        Simple and reliable swipe up using driver.swipe()
        """
        window_size = self.driver.get_window_size()

        # Calculate coordinates for a substantial swipe
        start_x = window_size['width'] * 0.5
        _start_y = window_size['height'] * start_y
        _end_y = window_size['height'] * end_y
        self.driver.swipe(start_x, _start_y, start_x, _end_y, duration)
        time.sleep(0.3)

    def swipe_down(self, duration=500):
        """
        Simple and reliable swipe down using driver.swipe()
        """
        window_size = self.driver.get_window_size()

        # Calculate coordinates for a substantial swipe (reverse of swipe_up)
        start_x = window_size['width'] * 0.5
        start_y = window_size['height'] * 0.3
        end_y = window_size['height'] * 0.7

        self.driver.swipe(start_x, start_y, start_x, end_y, duration)

        time.sleep(0.3)


