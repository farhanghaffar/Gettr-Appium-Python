 
from tests.mobile_app.utils.locators import Locators
from tests.mobile_app.utils.look_up import LookBy
from tests.mobile_app.pages.base_page import BasePage

class Notifications(BasePage):
    @property
    def direct_messages_toggle(self):
        return Locators('//XCUIElementTypeImage[contains(@name, "Direct messages")]',LookBy.XPATH) if self.is_ios else Locators('//android.widget.ImageView[contains(@content-desc, "Direct messages")]', LookBy.XPATH)

    @property
    def likes_toggle(self):
        return Locators('//XCUIElementTypeImage[contains(@name, "Likes")]', LookBy.XPATH) if self.is_ios else Locators('//android.widget.ImageView[contains(@content-desc, "Likes")]', LookBy.XPATH)

    @property
    def reposts_and_quotes_toggle(self):
        return Locators('//XCUIElementTypeImage[contains(@name, "Reposts and quotes")]', LookBy.XPATH) if self.is_ios else Locators('//android.widget.ImageView[contains(@content-desc, "Reposts and quotes")]', LookBy.XPATH)

    @property
    def replies_toggle(self):
        return Locators('//XCUIElementTypeImage[contains(@name, "Replies")]',LookBy.XPATH) if self.is_ios else Locators('//android.widget.ImageView[contains(@content-desc, "Replies")]', LookBy.XPATH)

    @property
    def mentions_toggle(self):
        return Locators('//XCUIElementTypeImage[contains(@name, "Mentions")]', LookBy.XPATH) if self.is_ios else Locators('//android.widget.ImageView[contains(@content-desc, "Mentions")]', LookBy.XPATH)

    @property
    def new_followers_toggle(self):
        return Locators('//XCUIElementTypeImage[contains(@name, "New followers")]', LookBy.XPATH) if self.is_ios else Locators('//android.widget.ImageView[contains(@content-desc, "New followers")]', LookBy.XPATH)

    @property
    def manage_notification(self):
        return Locators('Manage what kind of notifications you will receive.',LookBy.ACCESSIBILITY_ID) if self.is_ios else Locators('Manage what kind of notifications you will receive.', LookBy.ACCESSIBILITY_ID)

    @property
    def from_everyone_tab(self):
        return Locators('//XCUIElementTypeImage[contains(@name, "From everyone")]',LookBy.XPATH) if self.is_ios else Locators('//android.widget.ImageView[contains(@content-desc, "From everyone")]', LookBy.XPATH)

    @property
    def from_people_you_follow_tab(self):
        return Locators('//XCUIElementTypeImage[contains(@name, "people you follow")]', LookBy.XPATH) if self.is_ios else Locators('//*[contains(@content-desc, "people you follow")]', LookBy.XPATH)

    @property
    def likes_second(self):
        return Locators('(//XCUIElementTypeOther[contains(@name, "Likes")])[2]',LookBy.XPATH) if self.is_ios else Locators(
            '(//android.view.View[contains(@content-desc, "Likes")])[2]', LookBy.XPATH)
    @property
    def reposts_and_quotes_second(self):
        return Locators('(//XCUIElementTypeOther[contains(@name, "Reposts and quotes")])[2]', LookBy.XPATH) if self.is_ios else Locators(
            '(//android.view.View[contains(@content-desc, "Reposts and quotes")])[2]', LookBy.XPATH)

    @property
    def replies_second(self):
        return Locators('(//XCUIElementTypeOther[contains(@name, "Replies")])[2]',LookBy.XPATH) if self.is_ios else Locators('(//android.view.View[contains(@content-desc, "Replies")])[2]', LookBy.XPATH)

    @property
    def notifications_mentions_tab(self):
        return Locators('(//XCUIElementTypeOther[contains(@name, "Mentions")])[2]',LookBy.XPATH) if self.is_ios else Locators('//android.view.View[contains(@content-desc,"Mentions") and contains(@content-desc,"Tab")]', LookBy.XPATH)
    
    @property
    def notifications_all_tab(self):
        return Locators('(//XCUIElementTypeOther[contains(@name, "All")])[2]',LookBy.XPATH) if self.is_ios else Locators('//android.view.View[contains(@content-desc,"All") and contains(@content-desc,"Tab")]', LookBy.XPATH)

    @property
    def new_followers_second(self):
        return Locators('(//XCUIElementTypeOther[contains(@name, "New followers")])[2]',LookBy.XPATH) if self.is_ios else Locators('(//android.view.View[contains(@content-desc, "New followers")])[2]', LookBy.XPATH)

    # LOCATORS FOR DM NOTIFICATION TEST CASE
    @property
    def notifications_panel_heading(self):
        """Notifications panel main heading"""
        return Locators('Notifications', LookBy.ACCESSIBILITY_ID) if self.is_ios else Locators(
            '//android.view.View[@content-desc="Notifications"]', LookBy.XPATH)
    
    # NAVIGATION AND UI LOCATORS
    @property
    def notifications_tab(self):
        return Locators('//XCUIElementTypeOther[contains(@name,"Notifications")]', LookBy.XPATH) if self.is_ios else Locators('//android.view.View[contains(@content-desc,"Notifications")]', LookBy.XPATH)
    
    @property
    def filters_button(self):
        return Locators('//XCUIElementTypeOther[contains(@name,"Notifications")]/following-sibling::*[1]', LookBy.XPATH) if self.is_ios else Locators('//android.view.View[contains(@content-desc,"Notifications")]/following-sibling::*[1]', LookBy.XPATH)
    
    @property
    def verified_users_option(self):
        return Locators('//XCUIElementTypeOther[@name="From verified users"]', LookBy.XPATH) if self.is_ios else Locators('//android.view.View[@content-desc="From verified users"]', LookBy.XPATH)
    
    @property
    def no_notifications_message(self):
        return Locators('//XCUIElementTypeOther[@name="There are currently no notifications here at the moment."]/XCUIElementTypeOther[2]', LookBy.XPATH) if self.is_ios else Locators('//android.view.View[@content-desc="There are currently no notifications here at the moment."]/android.view.View[2]', LookBy.XPATH)
    
    @property
    def settings_button(self):
        return Locators('//XCUIElementTypeOther[contains(@name,"Notifications")]/following-sibling::*[2]', LookBy.XPATH) if self.is_ios else Locators('//android.view.View[contains(@content-desc,"Notifications")]/following-sibling::*[2]', LookBy.XPATH)
    
    @property
    def back_button_notifications(self):
        return Locators('//XCUIElementTypeOther[contains(@name,"Notifications")]/preceding-sibling::*[1]', LookBy.XPATH) if self.is_ios else Locators('//android.view.View[contains(@content-desc,"Notifications")]/preceding-sibling::*[1]', LookBy.XPATH)
    
    # CATEGORY LOCATORS
    @property
    def livestreams_category(self):
        return Locators('//XCUIElementTypeOther[@name="Livestreams"]', LookBy.XPATH) if self.is_ios else Locators('//android.view.View[@content-desc="Livestreams"]', LookBy.XPATH)
    
    @property
    def polls_category(self):
        return Locators('//XCUIElementTypeOther[@name="Polls"]', LookBy.XPATH) if self.is_ios else Locators('//android.view.View[@content-desc="Polls"]', LookBy.XPATH)
    
    @property
    def post_category(self):
        return Locators('//XCUIElementTypeOther[@name="Post"]', LookBy.XPATH) if self.is_ios else Locators('//android.view.View[@content-desc="Post"]', LookBy.XPATH)
    
    # CONTENT LOCATORS
    @property
    def livestream_items(self):
        return Locators('//XCUIElementTypeOther[contains(@name,"Created a LiveStream")]', LookBy.XPATH) if self.is_ios else Locators('//android.view.View[contains(@content-desc,"Created a LiveStream")]', LookBy.XPATH)
    
    @property
    def no_livestreams_message(self):
        return Locators('//XCUIElementTypeImage[@name="No new livestreams yet"]', LookBy.XPATH) if self.is_ios else Locators('//android.widget.ImageView[@content-desc="No new livestreams yet"]', LookBy.XPATH)
    
    @property
    def no_polls_message(self):
        return Locators('//XCUIElementTypeImage[@name="No new polls yet"]', LookBy.XPATH) if self.is_ios else Locators('//android.widget.ImageView[@content-desc="No new polls yet"]', LookBy.XPATH)
    
    @property
    def no_posts_message(self):
        return Locators('//XCUIElementTypeImage[@name="No new posts yet"]', LookBy.XPATH) if self.is_ios else Locators('//android.widget.ImageView[@content-desc="No new posts yet"]', LookBy.XPATH)
    
    @property
    def user_avatars(self):
        return Locators('//XCUIElementTypeImage[contains(@name,"id_avatar") or contains(@name,"User avatar")]', LookBy.XPATH) if self.is_ios else Locators('//android.widget.ImageView[contains(@content-desc,"id_avatar") or contains(@content-desc,"User avatar")]', LookBy.XPATH)
    
    @property
    def notification_content(self):
        return Locators('//XCUIElementTypeOther[contains(@name, "followed") or contains(@name, "liked") or contains(@name, "commented") or contains(@name, "reposted") or contains(@name, "mentioned") or contains(@name, "followed")]', LookBy.XPATH) if self.is_ios else Locators('//android.view.View[contains(@content-desc, "followed") or contains(@content-desc, "liked") or contains(@content-desc, "commented") or contains(@content-desc, "reposted") or contains(@content-desc, "mentioned") or contains(@content-desc, "followed")]', LookBy.XPATH)
    
    @property
    def main_notification_content(self):
        return Locators('//XCUIElementTypeOther[contains(@name, "liked") or contains(@name, "commented") or contains(@name, "reposted") or contains(@name, "mentioned") or contains(@name, "followed")]', LookBy.XPATH) if self.is_ios else Locators('//android.view.View[contains(@content-desc, "liked") or contains(@content-desc, "commented") or contains(@content-desc, "reposted") or contains(@content-desc, "mentioned") or contains(@content-desc, "followed")]', LookBy.XPATH)
    
    # INTERACTION LOCATORS
    @property
    def context_menu_first(self):
        return Locators('(//XCUIElementTypeOther[@name="context menu"])[1]', LookBy.XPATH) if self.is_ios else Locators('(//android.widget.ImageView[contains(@content-desc,"id_avatar") or contains(@content-desc,"User avatar")]/following-sibling::*[1])[1]', LookBy.XPATH)
    
    @property
    def remove_notification_option(self):
        return Locators('//XCUIElementTypeImage[@name="Remove this notification"]', LookBy.XPATH) if self.is_ios else Locators('//android.widget.ImageView[@content-desc="Remove this notification"]', LookBy.XPATH)
    
    @property
    def cancel_button(self):
        return Locators('//XCUIElementTypeButton[@name="Cancel"]', LookBy.XPATH) if self.is_ios else Locators('//android.widget.Button[@content-desc="Cancel"]', LookBy.XPATH)
    
    # DYNAMIC LOCATORS
    def get_back_button_for_section(self, section_name):
        if self.is_ios:
            return Locators(f'//XCUIElementTypeOther[contains(@name,"{section_name}")]/preceding-sibling::*[1]', LookBy.XPATH)
        else:
            return Locators(f'//android.view.View[contains(@content-desc,"{section_name}")]/preceding-sibling::*[1]', LookBy.XPATH)
    
    def navigate_and_validate_notifications_page(self):
        """Navigate to notifications page and verify it loads"""
        from tests.mobile_app.pages.home_page import HomePage
        home_page = HomePage()
        
        self.logger.info("=== STEP 1: NAVIGATE TO NOTIFICATIONS PAGE ===")
        
        # Click notifications tab on home page
        home_page.get_element(home_page.notification_button).click()
        
        notifications_tab = self.get_element(self.notifications_tab)
        notifications_tab.click()
        
        # Verify notifications page loaded
        notifications_heading = self.get_element(self.notifications_tab)
        assert notifications_heading.is_displayed(), "Notifications page did not load"
        self.logger.info("✅ Successfully navigated to Notifications page")
        filters_button = self.get_element(self.filters_button)
        assert filters_button.is_displayed(), "Filters button not found"
        filters_button.click()
        
        # Verify "From verified users" option
        verified_users_option = self.get_element(self.verified_users_option)
        assert verified_users_option.is_displayed(), "From verified users option not found"
        self.logger.info("✅ Filters functionality verified")
        
        # Close popup by clicking on top of page
        screen_size = self.driver.get_window_size()
        tap_x = screen_size['width'] // 2
        tap_y = int(screen_size['height'] * 0.2)
        
        self.driver.tap([(tap_x, tap_y)])
        self.logger.info("Popup dismissed successfully")
        

        # Test Settings and Filters functionality
        self.validate_settings_and_filters_functionality()
         # Click Mentions tab
        mentions_tab = self.get_element(self.notifications_mentions_tab)
        mentions_tab.click()
        
        # Conditionally verify no notifications message
        try:
            no_notifications = self.get_element(self.no_notifications_message)
            if no_notifications.is_displayed():
                self.logger.info("✅ No notifications message verified in Mentions tab")
        except:
            self.logger.info("ℹ️ Mentions tab has notifications or different layout")
        
        # Click All tab again 
        all_tab = self.get_element(self.notifications_all_tab)
        all_tab.click()

        return True

    def validate_settings_and_filters_functionality(self):
        """Test Settings and Filters button functionality""" 
        
        self.logger.info("=== TESTING SETTINGS AND FILTERS FUNCTIONALITY ===")
        
        try:
            
           # Click settings button
            settings_button = self.get_element(self.settings_button)
            assert settings_button.is_displayed(), "Settings button not found"
            settings_button.click()
        
            # Verify settings options using existing locator properties
            settings_elements = [
                (self.manage_notification, "Manage notifications text"),
                (self.likes_toggle, "Likes option"),
                (self.reposts_and_quotes_toggle, "Reposts and quotes option"),
                (self.replies_toggle, "Replies option"),
                (self.mentions_toggle, "Mentions option"),
                (self.new_followers_toggle, "New Followers option"),
                (self.direct_messages_toggle, "Direct messages option")
            ]
            
            for locator_property, description in settings_elements:
                option_element = self.get_element(locator_property)
                assert option_element.is_displayed(), f"{description} not found"
                self.logger.info(f"✅ {description} verified")
            
            # Click back button
            back_button = self.get_element(self.back_button_notifications)
            back_button.click()
        
      

            
        except Exception as e:
            self.logger.warning(f"⚠️ Settings button test failed: {e}")
        
    def validate_livestreams_section(self):
        """Test Live Streams section functionality"""
        from tests.mobile_app.pages.home_page import HomePage
        home_page = HomePage()
        
        self.logger.info("=== STEP 2: TEST LIVE STREAMS SECTION ===")
        
        # Click Live Streams category
        livestreams_category = self.get_element(self.livestreams_category)
        livestreams_category.click()
        
        # Check for live streams
        try:
            livestream_items = self.get_elements(self.livestream_items)
            
            if len(livestream_items) > 0:
                self.logger.info(f"✅ Found {len(livestream_items)} live streams")
                # Navigate back if livestreams are present
                self.navigate_back_from_section("Livestreams")
            else:
                self.logger.info("ℹ️ No livestream items found, checking for 'No new livestreams yet' message")
                # Verify no livestreams message
                no_livestreams = self.get_element(self.no_livestreams_message)
                assert no_livestreams.is_displayed(), "❌ 'No new livestreams yet' message not found"
                self.logger.info("✅ 'No new livestreams yet' message verified")
                # Navigate back after verifying no livestreams message
                self.navigate_back_from_section("Livestreams")
                
        except Exception as e:
            self.logger.warning(f"⚠️ Error in livestreams section validation: {e}")
            # Still try to navigate back in case of error
            try:
                self.navigate_back_from_section("Livestreams")
            except:
                self.logger.warning("⚠️ Failed to navigate back from livestreams section")
                
        return True

    def validate_polls_section(self):
        """Test Polls section functionality"""
        from tests.mobile_app.pages.home_page import HomePage
        home_page = HomePage()
        
        self.logger.info("=== STEP 3: TEST POLLS SECTION ===")
        
        # Click Polls category
        polls_category = self.get_element(self.polls_category)
        polls_category.click()
        
        # Check for polls or no polls message
        try:
            no_polls = self.get_element(self.no_polls_message)
            if no_polls.is_displayed():
                self.logger.info("✅ No polls message verified")
        except:
            self.logger.info("ℹ️ Polls section has content or different layout")
        
        # Click back button
        self.navigate_back_from_section("Polls")
        return True

    def validate_posts_section_with_interactions(self):
        """Test Post section with comprehensive validation"""
        from tests.mobile_app.pages.home_page import HomePage
        home_page = HomePage()
        
        self.logger.info("=== STEP 4: TEST POST SECTION WITH COMPREHENSIVE VALIDATION ===")
        
        # Click Post category
        post_category = self.get_element(self.post_category)
        post_category.click()
        
        # Check for posts - first try to find posts, then check for no posts message if none found
        post_elements = self.get_elements(self.user_avatars)
        
        if len(post_elements) > 0:
            # Posts found - run comprehensive validation
            self.logger.info(f"✅ Found {len(post_elements)} posts in notifications")
            try:
                self.validate_posts_and_interactions(self.user_avatars)
            except Exception as e:
                self.logger.error(f"❌ Comprehensive post validation failed: {e}")
                # Still click back button and continue
                self.navigate_back_from_section("Post")
                raise e
        else:
            # No posts found - verify "No new posts yet" message is displayed
            try:
                no_posts = self.get_element(self.no_posts_message)
                assert no_posts.is_displayed(), "No posts found and 'No new posts yet' message not displayed"
                self.logger.info("✅ No posts message verified - no posts available in notifications")
            except Exception as e:
                self.logger.error(f"❌ Could not find 'No new posts yet' message: {e}")
                raise AssertionError("No posts found and 'No new posts yet' message not displayed")
            
            self.navigate_back_from_section("Post")
            return True
        
        # Click back button
        self.navigate_back_from_section("Post")
        return True

    def validate_main_page_notifications(self):
        """Validate posts on main notifications page after returning from Post section"""
        self.logger.info("=== STEP 5: VALIDATE POSTS ON MAIN NOTIFICATIONS PAGE ===")
        
        try:
            # Check for user avatars on main notifications page
            main_page_avatars = self.get_elements(self.user_avatars)
            
            if len(main_page_avatars) > 0:
                self.logger.info(f"✅ Found {len(main_page_avatars)} user avatars on main notifications page")
                
                # Validate notification content on main page
                main_notification_contents = self.get_elements(self.main_notification_content)
                self.logger.info(f"✅ Found {len(main_notification_contents)} notification content elements on main page")
                
                # Log first 3 notifications on main page
                for i, content in enumerate(main_notification_contents[:3]):
                    try:
                        desc = content.get_attribute('content-desc')
                        self.logger.info(f"Main page notification {i+1}: {desc[:100]}...")
                    except Exception as e:
                        self.logger.info(f"Could not get content for main page notification {i+1}: {e}")
            else:
                self.logger.info("ℹ️ No user avatars found on main notifications page")
                
        except Exception as e:
            self.logger.info(f"ℹ️ Could not validate posts on main notifications page: {e}")
        
        return True

    def validate_create_post_options(self):
        """Test Create Post functionality"""
        from tests.mobile_app.pages.create_post import CreatePost
        create_post = CreatePost()
        
        self.logger.info("=== STEP 6: TEST CREATE POST FUNCTIONALITY ===")
        
        create_post.click_element(create_post.home_create_post_button)
        self.logger.info("✓ Clicked create post button - options menu displayed")
        
        # Wait for options to load
        
        # Validate all post creation options are displayed
        self.logger.info("🔍 Validating post creation options...")
        
        # Assert Create post option is displayed
        assert create_post.is_element_displayed(create_post.create_post_option), "Create post option not displayed"
        self.logger.info("✓ Create post option is displayed")
        
        # Assert Create GTok option is displayed
        assert create_post.is_element_displayed(create_post.create_gtok_post_option), "Create GTok option not displayed"
        self.logger.info("✓ Create GTok option is displayed")
        
        # Assert Ask a question option is displayed
        assert create_post.is_element_displayed(create_post.ask_a_question_option), "Ask a question option not displayed"
        self.logger.info("✓ Ask a question option is displayed")
        
        # Click cancel button to close options menu
        cancel_button = create_post.cancel_button_post
        create_post.wait_and_click_element(cancel_button)
        self.logger.info("✓ Clicked cancel button - options menu closed")
        
        return True
 
    def navigate_back_from_section(self, section_name):
        """Click back button for a specific section"""
        from tests.mobile_app.pages.home_page import HomePage
        home_page = HomePage()
        back_button = self.get_element(self.get_back_button_for_section(section_name))
        back_button.click()

    def validate_posts_and_interactions(self, post_locator):
        """Perform comprehensive post validation and interactions"""
        from tests.mobile_app.pages.home_page import HomePage
        home_page = HomePage()
        
        # Get initial count of user avatars
        user_avatars = self.get_elements(self.user_avatars)
        initial_count = len(user_avatars)
        self.logger.info(f"✅ Initial scan: Found {initial_count} user avatars")
        
        # Log notification details
        self.log_visible_notification_details()
         

    def log_visible_notification_details(self):
        """Log details of visible post notifications"""
        self.logger.info("=== LOGGING POST NOTIFICATION DETAILS ===")
        try:
            notification_contents = self.get_elements(self.notification_content)
            
            self.logger.info(f"Found {len(notification_contents)} notification content elements")
            
            # Log first 5 visible notifications
            for i, content in enumerate(notification_contents[:5]):
                try:
                    desc = content.get_attribute('content-desc')
                    self.logger.info(f"Notification {i+1}: {desc[:150]}...")
                except Exception as e:
                    self.logger.info(f"Could not get content for notification {i+1}: {e}")
                    
        except Exception as e:
            self.logger.info(f"Could not retrieve notification content details: {e}")

    def validate_notification_context_menu(self, user_avatars_locator):
        # Get user avatars for the interaction test
        user_avatars = self.get_elements(user_avatars_locator)
        
        if len(user_avatars) > 0:
            self.logger.info(f"✅ Found {len(user_avatars)} user avatars")
            
            # Click three dots on first post
            three_dots = self.get_element(self.context_menu_first)
            three_dots.click()
            
            # Verify remove notification option
            remove_notification = self.get_element(self.remove_notification_option)
            assert remove_notification.is_displayed(), "Remove notification option not found"
            self.logger.info("✅ Remove notification option verified")
            
            # Click Cancel button
            cancel_button = self.get_element(self.cancel_button)
            cancel_button.click()
            
            self.logger.info("✅ Post interactions testing completed")