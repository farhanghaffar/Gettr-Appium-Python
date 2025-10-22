from tests.mobile_app.pages.base_page import BasePage
from tests.mobile_app.utils.gestures import Gestures
from tests.mobile_app.utils.locators import Locators
from tests.mobile_app.utils.look_up import LookBy


class GoLivePage(BasePage):
    @property
    def go_live_option(self):
        return Locators('Go live', LookBy.ACCESSIBILITY_ID) if self.is_ios else Locators('Go live', LookBy.ACCESSIBILITY_ID)

    @property
    def go_live_edit_option(self):
        return Locators('**/XCUIElementTypeWindow[1]/XCUIElementTypeOther/XCUIElementTypeOther/XCUIElementTypeOther/XCUIElementTypeOther/XCUIElementTypeOther/XCUIElementTypeOther/XCUIElementTypeOther/XCUIElementTypeOther[2]/XCUIElementTypeOther[2]/XCUIElementTypeOther[3]/XCUIElementTypeImage[3]', LookBy.IOS_CLASS_CHAIN) if self.is_ios else Locators('Go live', LookBy.ACCESSIBILITY_ID)

    @property
    def title_field(self):
        return Locators('//XCUIElementTypeTextField[1]', LookBy.XPATH) if self.is_ios else Locators('', LookBy.ACCESSIBILITY_ID)

    @property
    def add_description_title(self):
        return Locators('//XCUIElementTypeStaticText[contains(@name,"Description")]', LookBy.XPATH) if self.is_ios else Locators('',LookBy.ACCESSIBILITY_ID)

    def get_first_visible_locator(self, locators: list):
        """
        Return the first visible locator from a list of locator definitions.
        """
        for locator in locators:
            try:
                element = self.get_element(locator)
                if element.is_displayed():
                    return locator
            except Exception:
                continue
        return None

    @property
    def edit_details_heading(self):
        return Locators('Edit details', LookBy.ACCESSIBILITY_ID) if self.is_ios else Locators('Go live',LookBy.ACCESSIBILITY_ID)

    @property
    def cancel_button(self):
        return Locators('Cancel', LookBy.ACCESSIBILITY_ID)

    @property
    def save_button(self):
        return Locators('Save', LookBy.ACCESSIBILITY_ID)

    @property
    def category_heading(self):
        return Locators('Category', LookBy.ACCESSIBILITY_ID)

    @property
    def thumbnail_heading(self):
        return Locators('Thumbnail', LookBy.ACCESSIBILITY_ID)

    @property
    def good_thumbnail_message(self):
        return Locators("A good thumbnail stands out and draws viewer's attention.", LookBy.ACCESSIBILITY_ID)

    @property
    def live_languages_heading(self):
        return Locators('Live language', LookBy.ACCESSIBILITY_ID)

    @property
    def select_languages_for_livestream(self):
        return Locators('Select the language of your Livestream', LookBy.ACCESSIBILITY_ID)

    @property
    def location(self):
        return Locators('Location', LookBy.ACCESSIBILITY_ID)

    @property
    def select_location_where_livestream_recorded(self):
        return Locators('Select where your livestream was recorded', LookBy.ACCESSIBILITY_ID)

    @property
    def title_heading(self):
        return Locators('Title', LookBy.ACCESSIBILITY_ID)

    @property
    def go_live_option(self):
        return Locators('Go live', LookBy.ACCESSIBILITY_ID) if self.is_ios else Locators('Go live',
                                                                                         LookBy.ACCESSIBILITY_ID)

    @property
    def go_live_option(self):
        return Locators('Go live', LookBy.ACCESSIBILITY_ID) if self.is_ios else Locators('Go live',
                                                                                         LookBy.ACCESSIBILITY_ID)



    @property
    def mic_icon(self):
        return Locators('Mic', LookBy.ACCESSIBILITY_ID) if self.is_ios else Locators('Mic',LookBy.ACCESSIBILITY_ID)

    @property
    def chat_icon(self):
        return Locators('Chat', LookBy.ACCESSIBILITY_ID) if self.is_ios else Locators('Chat',LookBy.ACCESSIBILITY_ID)

    @property
    def flip_camera_icon(self):
        return Locators('Flip', LookBy.ACCESSIBILITY_ID) if self.is_ios else Locators('Flip', LookBy.ACCESSIBILITY_ID)

    @property
    def go_live_button(self):
        return Locators('Go Live', LookBy.ACCESSIBILITY_ID) if self.is_ios else Locators('Go Live', LookBy.ACCESSIBILITY_ID)


    # with retry if visible then verify else dnt fail
    # @property
    # def test_post_notification(self):
    #     if self.is_ios:
    #         return Locators(u'test\u00A0post\u2011notification\n[United\u00A0States\u00A0of\u00A0America,\u00A0USA]',LookBy.ACCESSIBILITY_ID )
    #     else:
    #         return Locators(u'test\u00A0post\u2011notification\n[United\u00A0States\u00A0of\u00A0America,\u00A0USA]', LookBy.ACCESSIBILITY_ID)
    @property
    def post_notification(self):
        locators = [
            Locators(u'test\u00A0post\u2011notification\n[United\u00A0States\u00A0of\u00A0America,\u00A0USA]',
                     LookBy.ACCESSIBILITY_ID),
            Locators(u'Alex_7777777_SI-EN-2-CN_2025-07-04\nUnited Arab Emirates', LookBy.ACCESSIBILITY_ID)
        ]
        return self.get_first_visible_locator(locators)
    @property
    def food(self):
        return Locators('Food', LookBy.ACCESSIBILITY_ID)

    # @property
    # def just_for_fun(self):
    #     return Locators('Just for Fun', LookBy.ACCESSIBILITY_ID)
    #
    # @property
    # def user_name(self):
    #     return Locators(u'Alex_7777777_SI‑EN‑2‑CN_2025‑07‑04\nUnited Arab Emirates', LookBy.ACCESSIBILITY_ID)

    @property
    def tech(self):
        return Locators('Tech', LookBy.ACCESSIBILITY_ID)

    @property
    def business(self):
        return Locators('Business', LookBy.ACCESSIBILITY_ID)

    def verify_element_visibility(self, locator, name: str):
        """
        Soft check: log element visibility but never fail the test.
        """
        try:
            elem = self.get_element(locator)
            if elem.is_displayed():
                self.logger.info(f"✅ {name} tab is displayed")
                return True
            else:
                self.logger.info(f"⚠️ {name} is present but hidden")
                return False
        except Exception:
            self.logger.info(f"⚠️ {name} not found")
            return False

    def validate_edit_all_elements_visibility(self):
        elements_to_validate = {
            "Cancel button": self.cancel_button,
            "Save button": self.save_button,
            "Title heading": self.title_heading,
            "Edit details heading": self.edit_details_heading,
            "Title input field": self.title_field,
            "Add description title": self.add_description_title,
            "Category heading": self.category_heading,
            "Thumbnail heading": self.thumbnail_heading,
            "Good thumbnail message": self.good_thumbnail_message,
            "Live languages heading": self.live_languages_heading,
            "Select languages text": self.select_languages_for_livestream,
            "Location heading": self.location,
            "Select location text": self.select_location_where_livestream_recorded,
        }

        for name, locator in elements_to_validate.items():
            try:
                # 👇 Swipe before checking "Location" fields
                if "Location" in name:
                    self.swipe_up(end_y=Gestures.END_Y_HIGH)

                element = self.get_element(locator)
                if element.is_displayed():
                    self.logger.info(f"✅ {name} is displayed")
                else:
                    self.logger.warning(f"⚠️ {name} is not visible")
            except Exception:
                self.logger.warning(f"⚠️ {name} not found on the page")





