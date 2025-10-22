from tests.mobile_app.pages.base_page import BasePage
from tests.mobile_app.utils.locators import Locators
from tests.mobile_app.utils.look_up import LookBy


class HelpFeedback(BasePage):
    @property
    def help_feedback_heading(self):
        return Locators('Help & Feedback', LookBy.ACCESSIBILITY_ID) if self.is_ios else Locators('Help & Feedback',LookBy.ACCESSIBILITY_ID)
    @property
    def help_center(self):
        return Locators('//XCUIElementTypeStaticText[contains(@name, "Help center")]',LookBy.XPATH) if self.is_ios else Locators('//android.view.View[contains(@content-desc, "Help center")]',LookBy.XPATH)

    @property
    def feedback(self):
        return Locators('//XCUIElementTypeStaticText[contains(@name, "Feedback")]',LookBy.XPATH) if self.is_ios else Locators('//android.view.View[contains(@content-desc, "Report bugs")]', LookBy.XPATH)

    @property
    def need_help(self):
        return Locators('//XCUIElementTypeStaticText[@name="IBGPromptVCHeaderAccessibilityIdentifier"]',LookBy.XPATH) if self.is_ios else Locators('com.gettr.gettr:id/instabug_fragment_title', LookBy.ID)

    @property
    def report_bug(self):
        return Locators('Report a bug',LookBy.ACCESSIBILITY_ID) if self.is_ios else Locators('//android.widget.TextView[contains(@text, "Report a bug")]', LookBy.XPATH)

    @property
    def suggest_improvement(self):
        return Locators('Suggest an improvement',LookBy.ACCESSIBILITY_ID) if self.is_ios else Locators('//android.widget.TextView[contains(@text, "Suggest an improvement")]', LookBy.XPATH)

    @property
    def ask_question(self):
        return Locators('Ask a question',LookBy.ACCESSIBILITY_ID) if self.is_ios else Locators('//android.widget.TextView[contains(@text, "Ask a question")]', LookBy.XPATH)

    @property
    def cancel_button(self):
        return Locators('Cancel', LookBy.ACCESSIBILITY_ID) if self.is_ios else Locators('//android.widget.Button[@resource-id="com.gettr.gettr:id/instabug_prompt_cancel_btn"]', LookBy.XPATH)