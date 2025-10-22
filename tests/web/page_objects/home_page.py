import os
from tests.web.utils.look_up import LookBy
from tests.web.utils.locators import Locators
from tests.web.page_objects.base_page import BasePage
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

class HomePage(BasePage):
    def __init__(self, driver, logger=None):
        super().__init__(driver, logger)
        self.base_url = os.getenv("BASE_URL")
        self.reply_count_before = 0

    @property
    def like_count_rel(self):
        return Locators(".//p", LookBy.XPATH)

    @property
    def repost_count_rel(self):
        return Locators(".//p", LookBy.XPATH)

    @property
    def tooltip_repost_btn(self):
        return Locators("//div[@role='tooltip']//button[.//p[contains(text(), 'Repost')]]", LookBy.XPATH)

    @property
    def bottom_bar(self):
        return Locators(".dialogContainer .bottom-bar", LookBy.CSS_SELECTOR)

    @property
    def bookmark_button(self):
        return Locators("button.bookmark", LookBy.CSS_SELECTOR)

    @property
    def bookmark_button_title(self):
        return Locators("button.bookmark[title='Bookmark']", LookBy.CSS_SELECTOR)

    @property
    def bookmark_button_untitle(self):
        return Locators("button.bookmark[title='Unbookmark']", LookBy.CSS_SELECTOR)

    @property
    def reply_button_rel(self):
        return Locators(".//button[contains(@class, 'comment') and @aria-label='tip']", LookBy.XPATH)

    @property
    def reply_count_rel(self):
        return Locators(".//p[contains(@class, 'MuiTypography-body1')]", LookBy.XPATH)

    @property
    def reply_popup_btn(self):
        return Locators(".//button[p[contains(text(), 'Reply')]]", LookBy.XPATH)

    @property
    def post(self):
        return Locators("//div[@data-index and @data-known-size and @data-item-index]", LookBy.XPATH)

    @property
    def like_button_rel(self):
        return Locators(".//button[contains(@class, 'like') and (@title='Like' or @aria-label='Like')]", LookBy.XPATH)

    @property
    def repost_button_rel(self):
        return Locators(".//button[contains(@class, 'repost') and (@title='Repost' or @aria-label='repost')]", LookBy.XPATH)

    @property
    def comment_button_rel(self):
        return Locators(".//button[contains(@aria-label, 'Comment') or contains(@data-testid, 'comment')]", LookBy.XPATH)

    def get_reply_button_for_post(self, post_elem):
        return self.get_element_in_parent(post_elem, self.reply_button_rel)

    def get_reply_count_elem_for_post(self, post_elem):
        return self.get_element_in_parent(post_elem, self.reply_count_rel)

    def get_bottom_bar(self):
        bottom_bar = self.get_element(self.bottom_bar)
        assert bottom_bar is not None, "bottom_bar with .dialogContainer not found!"
        return bottom_bar

    def get_reply_popup_btn(self, bottom_bar_elem):
        return self.get_element_in_parent(bottom_bar_elem, self.reply_popup_btn)

    def get_nth_post(self, n=1):
        self.wait_for_timeout(2000) # Wait for posts to load
        posts = self.get_elements(self.post)
        if len(posts) >= n:
            return posts[n-1]
        else:
            raise AssertionError(f"Less than {n} posts found on the home page.")

    def get_like_button_for_post(self, post_elem):
        return self.get_element_in_parent(post_elem, self.like_button_rel)

    def get_repost_button_for_post(self, post_elem):
        return self.get_element_in_parent(post_elem, self.repost_button_rel)

    def get_comment_button_for_post(self, post_elem):
        return self.get_element_in_parent(post_elem, self.comment_button_rel)

    def scroll_down(self, pixels=500):
        self.driver.execute_script(f"window.scrollBy(0, {pixels});")
        self.wait_for_timeout(1000)
        self.log(f"Scrolled down by {pixels} pixels")

    def get_like_count_elem_for_post(self, post_elem):
        return self.get_element_in_parent(post_elem, self.like_count_rel)

    def get_repost_count_elem_for_post(self, post_elem):
        return self.get_element_in_parent(post_elem, self.repost_count_rel)

    def get_tooltip_repost_btn(self):
        return self.get_element(self.tooltip_repost_btn)

    def load_home_page(self, base_url=None):
        """
        Loads the home page and waits for it to be ready.
        If base_url is not provided, uses the class BASE_URL.
        """
        self.driver.get(self.base_url)
        self.wait_for_page_to_load()

    def get_count_from_element_text(self, elem):
        """
        Extracts an integer count from an element's text, removing commas and whitespace.
        Returns 0 if conversion fails.
        """
        try:
            text = elem.text.replace(',', '').strip()
            return int(text)
        except Exception:
            self.log(f"Failed to extract count from element text: '{getattr(elem, 'text', '')}'", level=30)
            return 0

    def enter_reply_text_in_quill_editor(self, text):
        """
        Enters the given text into the Quill editor in the reply popup using JS.
        """
        quill_script = (
            "var editorDiv = document.querySelector('.dialogContainer .post-composer .ql-editor');"
            "var quill = null;"
            "for (var key in editorDiv) {"
            "    if (key.startsWith('__quill')) { quill = editorDiv[key]; break; }"
            "}"
            "if (quill) {"
            "    quill.setText(arguments[0]);"
            "    console.log('Set via Quill API');"
            "} else {"
            "    editorDiv.innerHTML = '<p>' + arguments[0] + '</p>';"
            "    editorDiv.dispatchEvent(new Event('input', {bubbles: true}));"
            "    console.log('Set via innerHTML and input event');"
            "}"
        )
        self.driver.execute_script(quill_script, text)
        self.log("Dummy text entered in reply editor (JS with input event)")

    
    def wait_until_clickable(self, element):
        """
        Waits until the given element is clickable. If a Locators object is provided, uses its time_out value.
        """
        WebDriverWait(self.driver, Locators.time_out).until(EC.element_to_be_clickable(element))

    def reply_to_post(self, post, reply_text):
        """
        Finds the reply button for a post, logs the count, clicks it, and enters reply text in the Quill editor.
        """
        reply_btn = self.get_reply_button_for_post(post)
        reply_count_elem = self.get_reply_count_elem_for_post(reply_btn)
        self.reply_count_before = self.get_count_from_element_text(reply_count_elem)
        self.log(f"Reply button count before click: {self.reply_count_before}")
        reply_btn.click()
        self.wait_for_timeout(2000)  # Wait for the reply popup to appear

        self.enter_reply_text_in_quill_editor(reply_text)
        bottom_bar = self.get_bottom_bar()
        reply_popup_btn = self.get_reply_popup_btn(bottom_bar)
        self.wait_until_clickable(reply_popup_btn)
        reply_popup_btn.click()
        self.log("Reply button in popup clicked")
        self.wait_for_timeout(2000)  # Wait for the reply to be processed

    def check_reply_increase(self, post):
        """
        Checks that the reply count for a post has increased by 1 after replying.
        """
        reply_btn = self.get_reply_button_for_post(post)
        reply_count_elem = self.get_reply_count_elem_for_post(reply_btn)
        reply_count_after = self.get_count_from_element_text(reply_count_elem)
        assert reply_count_after == self.reply_count_before + 1, f"Reply count should increase by 1 after reply (before: {self.reply_count_before}, after: {reply_count_after})"
        self.log("Reply count increased by 1 as expected")
    
    def like_post_and_check_decrease(self, like_btn):
        """
        Clicks like button again to unlike/dislike, checks that the like count decreases by 1, and logs the result.
        """
        like_count_elem = self.get_like_count_elem_for_post(like_btn)
        like_count_before = self.get_count_from_element_text(like_count_elem)
        like_btn.click()
        self.wait_for_timeout(1500)
        like_count_after = self.get_count_from_element_text(like_count_elem)
        self.log(f"Like count after unlike: {like_count_after}")
        assert like_count_after == like_count_before - 1, f"Like count should decrease by 1 after unliking (before: {like_count_before}, after: {like_count_after})"
        self.log("Like button clicked again and count decreased for post")

    def like_post_and_check_increase(self, like_btn):
        """
        Likes a post, checks that the like count increases by 1, and logs the result.
        """
        like_count_elem = self.get_like_count_elem_for_post(like_btn)
        like_count_before = self.get_count_from_element_text(like_count_elem)
        self.log(f"Like count before click: {like_count_before}")
        like_btn.click()
        self.wait_for_timeout(1500)
        like_count_after = self.get_count_from_element_text(like_count_elem)
        self.log(f"Like count after click: {like_count_after}")
        assert like_count_after == like_count_before + 1, f"Like count should increase by 1 after click (before: {like_count_before}, after: {like_count_after})"
        self.log("Like button clicked and count increased for post")

    def repost_post_and_check_increase(self, post):
        """
        Reposts a post, handles the tooltip, checks that the repost count increases by 1, and logs the result.
        """
        repost_btn = self.get_repost_button_for_post(post)
        repost_count_elem = self.get_repost_count_elem_for_post(repost_btn)
        repost_count_before = self.get_count_from_element_text(repost_count_elem)
        self.log(f"Repost count before click: {repost_count_before}")
        repost_btn.click()

        tooltip_repost_btn = self.get_tooltip_repost_btn()
        tooltip_repost_btn.click()
        repost_count_after = self.get_count_from_element_text(repost_count_elem)
        self.log(f"Repost count after click: {repost_count_after}")
        assert repost_count_after == repost_count_before + 1, f"Repost count should increase by 1 after click (before: {repost_count_before}, after: {repost_count_after})"
        self.log("Repost button clicked and count increased for post")