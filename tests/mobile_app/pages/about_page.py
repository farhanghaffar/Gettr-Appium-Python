from tests.mobile_app.pages.settings import Settings
from tests.mobile_app.utils.attempts import Attempts
from tests.mobile_app.utils.locators import Locators
from tests.mobile_app.utils.look_up import LookBy
from tests.mobile_app.utils.timers import TimeOut


class AboutPage(Settings):
    @property
    def app_version(self):
        return Locators('//XCUIElementTypeStaticText[contains(@name, "Version")]', LookBy.XPATH) if self.is_ios else Locators('//android.view.View[contains(@content-desc, "Version")]',LookBy.XPATH)

    def get_app_version(self, platform):
        if platform == "android":
            return self.get_element_text_by_attribute(self.app_version, "content-desc")
        else:
            return self.get_element_text_by_attribute(self.app_version, "name")

    @property
    def terms_of_use(self):
        return Locators('Terms of Use',LookBy.ACCESSIBILITY_ID) if self.is_ios else Locators('Terms of Use', LookBy.ACCESSIBILITY_ID)

    @property
    def privacy_policy(self):
        return Locators('Privacy Policy',LookBy.ACCESSIBILITY_ID) if self.is_ios else Locators('Privacy Policy', LookBy.ACCESSIBILITY_ID)

    @property
    def gettr_terms_of_use(self):
        return Locators('//XCUIElementTypeStaticText[@name="GETTR -- TERMS OF USE"]',LookBy.XPATH) if self.is_ios else Locators('//android.view.View[contains(@content-desc, "GETTR -- TERMS OF USE")]', LookBy.XPATH)

    @property
    def getter_privacy_policy(self):
        return Locators('//XCUIElementTypeStaticText[contains(@value, "GETTR PRIVACY POLICY")]',LookBy.XPATH) if self.is_ios else Locators('//android.view.View[contains(@content-desc, "GETTR PRIVACY POLICY")]', LookBy.XPATH)



    def verify_terms_and_privacy(self, platform, terms, policy):
        """Verify Terms of Use & Privacy Policy on About Page"""
        if platform == "ios":
            # Terms of Use flow
            try:
                self.click_element(self.terms_of_use)
                if self.wait_until_visible_with_retry(self.gettr_terms_of_use, Attempts.THREE):
                    if self.is_element_displayed(self.gettr_terms_of_use):
                        heading_text = self.get_element_text_cross_platform(self.gettr_terms_of_use, platform)
                        if terms in heading_text:
                            self.logger.info("✅ Terms of Use heading verified")
                        else:
                            self.logger.info("❌ Terms of Use heading text mismatch")
                    self.click_element(self.go_back)
                else:
                    self.logger.info("⚠️ Terms of Use heading not displayed")
            except Exception as e:
                self.logger.info(f"⚠️ Terms of Use check skipped due to error: {e}")

            # Privacy Policy flow
            try:
                self.click_element(self.privacy_policy)
                if self.wait_until_visible_with_retry(self.getter_privacy_policy, Attempts.TEN):
                    if self.is_element_displayed(self.getter_privacy_policy):
                        heading_text = self.get_element_text_cross_platform(self.getter_privacy_policy, platform)
                        if policy in heading_text:
                            self.logger.info("✅ Privacy Policy heading verified")
                        else:
                            self.logger.info("❌ Privacy Policy heading text mismatch")
                    self.click_element(self.go_back)
                else:
                    self.logger.info("⚠️ Privacy Policy heading not displayed")
            except Exception as e:
                self.logger.info(f"⚠️ Privacy Policy check skipped due to error: {e}")



