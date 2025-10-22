from tests.mobile_app.pages.base_page import BasePage
from tests.mobile_app.utils.locators import Locators
from tests.mobile_app.utils.look_up import LookBy

class SidebarPage(BasePage):
    """Page Object Model for Sidebar Menu functionality"""

    # Sidebar Menu Locators
    @property
    def sidebar_profile(self):
        """Profile option in sidebar menu"""
        return Locators('Profile', LookBy.ACCESSIBILITY_ID) if self.is_ios else Locators(
            '//android.view.View[@content-desc="Profile"]',
            LookBy.XPATH)

    @property
    def sidebar_messages(self):
        """Messages option in sidebar menu"""
        return Locators('Messages', LookBy.ACCESSIBILITY_ID) if self.is_ios else Locators(
            '//android.view.View[@content-desc="Messages"]',
            LookBy.XPATH)

    @property
    def sidebar_bookmarks(self):
        """Bookmarks option in sidebar menu"""
        return Locators('Bookmarks', LookBy.ACCESSIBILITY_ID) if self.is_ios else Locators(
            '//android.view.View[@content-desc="Bookmarks"]',
            LookBy.XPATH)

    @property
    def sidebar_analytics(self):
        """Analytics option in sidebar menu"""
        return Locators('Analytics', LookBy.ACCESSIBILITY_ID) if self.is_ios else Locators(
            '//android.view.View[@content-desc="Analytics"]',
            LookBy.XPATH)

    @property
    def sidebar_downloads(self):
        """Downloads option in sidebar menu"""
        return Locators('Downloads', LookBy.ACCESSIBILITY_ID) if self.is_ios else Locators(
            '//android.view.View[@content-desc="Downloads"]',
            LookBy.XPATH)

    @property
    def sidebar_help_feedback(self):
        """Help & feedback option in sidebar menu"""
        return Locators('Help & feedback', LookBy.ACCESSIBILITY_ID) if self.is_ios else Locators(
            '//android.view.View[@content-desc="Help & feedback"]',
            LookBy.XPATH)

    @property
    def sidebar_about(self):
        """About option in sidebar menu"""
        return Locators('About', LookBy.ACCESSIBILITY_ID) if self.is_ios else Locators(
            '//android.view.View[@content-desc="About"]',
            LookBy.XPATH)

    @property
    def sidebar_dark_mode(self):
        """Dark mode option in sidebar menu"""
        return Locators('Dark mode System', LookBy.ACCESSIBILITY_ID) if self.is_ios else Locators(
            '//android.view.View[@content-desc="Dark mode\nSystem"]',
            LookBy.XPATH)

    @property
    def sidebar_settings(self):
        """Settings option in sidebar menu"""
        return Locators('Settings', LookBy.ACCESSIBILITY_ID) if self.is_ios else Locators(
            '//android.widget.ImageView[@content-desc="Settings"]',
            LookBy.XPATH)

    # Sidebar Menu Methods
    def open_sidebar_menu(self, home_page):
        """Click on avatar button to open sidebar menu"""
        self.logger.info("🔍 Opening sidebar menu...")
        self.click_element(home_page.avatar_button)
        self.wait_for_content_to_load()
        self.logger.info("✓ Sidebar menu opened")

    def validate_sidebar_menu_options(self):
        """Validate all sidebar menu options are present"""
        self.logger.info("🔍 Validating sidebar menu options...")
        
        sidebar_options = [
            ("Profile", self.sidebar_profile),
            ("Messages", self.sidebar_messages),
            ("Bookmarks", self.sidebar_bookmarks),
            ("Analytics", self.sidebar_analytics),
            ("Downloads", self.sidebar_downloads),
            ("Help & feedback", self.sidebar_help_feedback),
            ("About", self.sidebar_about),
            ("Dark mode", self.sidebar_dark_mode),
            ("Settings", self.sidebar_settings)
        ]
        
        validated_options = []
        for option_name, locator in sidebar_options:
            try:
                element = self.get_element(locator)
                assert element.is_displayed(), f"{option_name} option is not visible"
                validated_options.append(option_name)
                self.logger.info(f"✓ {option_name} option validated")
            except Exception as e:
                self.logger.error(f"✗ {option_name} option validation failed: {e}")
                raise AssertionError(f"Sidebar option '{option_name}' not found or not visible")
        
        self.logger.info(f"✓ All {len(validated_options)} sidebar menu options validated successfully")
        return validated_options

    def click_sidebar_option(self, option_name):
        """Click on a specific sidebar menu option"""
        option_map = {
            "Profile": self.sidebar_profile,
            "Messages": self.sidebar_messages,
            "Bookmarks": self.sidebar_bookmarks,
            "Analytics": self.sidebar_analytics,
            "Downloads": self.sidebar_downloads,
            "Help & feedback": self.sidebar_help_feedback,
            "About": self.sidebar_about,
            "Dark mode": self.sidebar_dark_mode,
            "Settings": self.sidebar_settings
        }
        
        if option_name not in option_map:
            raise ValueError(f"Unknown sidebar option: {option_name}")
        
        self.logger.info(f"🔍 Clicking on {option_name} option...")
        self.click_element(option_map[option_name])
        self.wait_for_content_to_load()
        self.logger.info(f"✓ Clicked on {option_name} option")

    # Profile Page Locators
    @property
    def edit_profile_button(self):
        """Edit Profile button on profile page"""
        return Locators('Edit Profile', LookBy.ACCESSIBILITY_ID) if self.is_ios else Locators(
            '//android.view.View[@content-desc="Edit Profile"]',
            LookBy.XPATH)

    @property
    def profile_name(self):
        """Profile name (next sibling of Edit Profile)"""
        return Locators('Profile Name', LookBy.ACCESSIBILITY_ID) if self.is_ios else Locators(
            '//android.view.View[@content-desc="Edit Profile"]/following-sibling::android.view.View[@content-desc][1]',
            LookBy.XPATH)

    @property
    def profile_id(self):
        """Profile ID (contains @)"""
        return Locators('Profile ID', LookBy.ACCESSIBILITY_ID) if self.is_ios else Locators(
            '//android.view.View[@content-desc="Edit Profile"]/following-sibling::android.view.View[contains(@content-desc, "@")][1]',
            LookBy.XPATH)

    @property
    def following_count(self):
        """Following count"""
        return Locators('Following', LookBy.ACCESSIBILITY_ID) if self.is_ios else Locators(
            '//android.view.View[contains(@content-desc, "Following")]',
            LookBy.XPATH)

    @property
    def followers_count(self):
        """Followers count"""
        return Locators('Followers', LookBy.ACCESSIBILITY_ID) if self.is_ios else Locators(
            '//android.view.View[contains(@content-desc, "Followers")]',
            LookBy.XPATH)

    @property
    def joined_date(self):
        """Joined date"""
        return Locators('Joined', LookBy.ACCESSIBILITY_ID) if self.is_ios else Locators(
            '//android.view.View[contains(@content-desc, "Joined")]',
            LookBy.XPATH)

    @property
    def profile_tabs(self):
        """All profile tabs"""
        return Locators('Profile Tabs', LookBy.ACCESSIBILITY_ID) if self.is_ios else Locators(
            '//android.view.View[contains(@content-desc, "Tab") and contains(@content-desc, "Posts")]/parent::*/android.view.View',
            LookBy.XPATH)

    @property
    def add_post_button(self):
        """Add post button"""
        return Locators('Add Post', LookBy.ACCESSIBILITY_ID) if self.is_ios else Locators(
            '//android.widget.Button[@content-desc="Home post"]/android.widget.ImageView',
            LookBy.XPATH)

    # Edit Profile Locators
    @property
    def edit_name_field(self):
        """Name edit field in edit profile"""
        return Locators('Name Field', LookBy.ACCESSIBILITY_ID) if self.is_ios else Locators(
            '//android.view.View[@content-desc="Name"]/android.widget.EditText',
            LookBy.XPATH)

    @property
    def edit_bio_field(self):
        """Bio edit field in edit profile"""
        return Locators('Bio Field', LookBy.ACCESSIBILITY_ID) if self.is_ios else Locators(
            '//android.view.View[@content-desc="Bio"]/android.widget.EditText',
            LookBy.XPATH)

    @property
    def edit_location_field(self):
        """Location edit field in edit profile"""
        return Locators('Location Field', LookBy.ACCESSIBILITY_ID) if self.is_ios else Locators(
            '//android.view.View[@content-desc="Location"]/android.widget.EditText',
            LookBy.XPATH)

    @property
    def save_button(self):
        """Save button in edit profile"""
        return Locators('Save', LookBy.ACCESSIBILITY_ID) if self.is_ios else Locators(
            '//android.view.View[@content-desc="Save"]',
            LookBy.XPATH)

    @property
    def profile_saved_popup(self):
        """Profile saved confirmation popup"""
        return Locators('Profile Saved', LookBy.ACCESSIBILITY_ID) if self.is_ios else Locators(
            '//android.widget.ImageView[@content-desc="Your profile was saved."]',
            LookBy.XPATH)

    
    
    
    # Profile Page Methods
    def navigate_to_profile_from_sidebar(self, home_page):
        """Navigate to profile page from sidebar menu"""
        self.logger.info("🔍 Navigating to profile from sidebar...")
        self.open_sidebar_menu(home_page)
        self.click_sidebar_option("Profile")
        self.wait_for_content_to_load()
        self.logger.info("✓ Navigated to profile page")

    def validate_profile_details(self):
        """Validate all profile details are displayed correctly"""
        self.logger.info("🔍 Validating profile details...")
        
        profile_elements = [
            ("Edit Profile Button", self.edit_profile_button),
            ("Profile Name", self.profile_name),
            ("Profile ID", self.profile_id),
            ("Following Count", self.following_count),
            ("Followers Count", self.followers_count),
            ("Joined Date", self.joined_date),
            ("Add Post Button", self.add_post_button)
        ]
        
        validated_elements = []
        for element_name, locator in profile_elements:
            try:
                element = self.get_element(locator)
                assert element.is_displayed(), f"{element_name} is not visible"
                
                # Get element content for logging
                content = element.get_attribute('content-desc') or element.text or 'Element found'
                validated_elements.append({"name": element_name, "content": content})
                self.logger.info(f"✓ {element_name} validated: {content}")
            except Exception as e:
                self.logger.error(f"✗ {element_name} validation failed: {e}")
                raise AssertionError(f"Profile element '{element_name}' not found or not visible")
        
        self.logger.info(f"✓ All {len(validated_elements)} profile elements validated successfully")
        return validated_elements

    def get_profile_tabs(self):
        """Get all profile tab titles"""
        self.logger.info("🔍 Getting profile tab titles...")
        
        try:
            tab_elements = self.get_elements(self.profile_tabs)
            tab_titles = []
            
            for tab in tab_elements:
                tab_content = tab.get_attribute('content-desc') or tab.text
                if tab_content and tab_content.strip():
                    tab_titles.append(tab_content.strip())
                    self.logger.info(f"✓ Found tab: {tab_content}")
            
            self.logger.info(f"✓ Found {len(tab_titles)} profile tabs")
            return tab_titles
            
        except Exception as e:
            self.logger.error(f"✗ Failed to get profile tabs: {e}")
            raise AssertionError(f"Could not retrieve profile tabs: {e}")

    def complete_profile_validation_workflow(self, home_page):
        """Complete profile validation workflow from sidebar"""
        self.logger.info("🚀 Starting complete profile validation workflow...")
        
        # Step 1: Navigate to profile from sidebar
        self.navigate_to_profile_from_sidebar(home_page)
        
        # Step 2: Validate all profile details
        profile_details = self.validate_profile_details()
        
        # Step 3: Get all profile tabs
        profile_tabs = self.get_profile_tabs()
        
        workflow_results = {
            "profile_details": profile_details,
            "profile_tabs": profile_tabs,
            "total_elements_validated": len(profile_details),
            "total_tabs_found": len(profile_tabs)
        }
        
        self.logger.info(f"✅ Profile validation workflow completed successfully")
        self.logger.info(f"📊 Results: {len(profile_details)} elements, {len(profile_tabs)} tabs validated")
        
        return workflow_results

    # Edit Profile Methods
    def get_current_profile_values(self):
        """Get current profile values before editing for restoration"""
        self.logger.info("📋 Getting current profile values for restoration...")
        
        # Click edit profile to access fields
        self.click_element(self.edit_profile_button)
        self.wait_for_content_to_load()
        
        current_values = {}
        
        try:
            # Get current name
            name_field = self.get_element(self.edit_name_field)
            current_values['name'] = name_field.text or name_field.get_attribute('text') or ''
            
            # Get current bio
            bio_field = self.get_element(self.edit_bio_field)
            current_values['bio'] = bio_field.text or bio_field.get_attribute('text') or ''
            
            # Get current location
            location_field = self.get_element(self.edit_location_field)
            current_values['location'] = location_field.text or location_field.get_attribute('text') or ''
            
            self.logger.info(f"✓ Current values captured: Name='{current_values['name']}', Bio='{current_values['bio']}', Location='{current_values['location']}'")
            
        except Exception as e:
            self.logger.error(f"✗ Failed to get current profile values: {e}")
            current_values = {'name': '', 'bio': '', 'location': ''}
        
        return current_values

    def edit_profile_fields(self, name=None, bio=None, location=None):
        """Edit profile fields with new values"""
        self.logger.info("✏️ Editing profile fields...")
        
        edited_fields = []
        
        if name is not None:
            self.logger.info(f"Editing name field to: {name}")
            # Clear and set name field
            self._clear_and_set_field(self.edit_name_field, name, "Name")
            edited_fields.append(f"Name: '{name}'")
            self.logger.info(f"✓ Updated name to: {name}")
        
        if bio is not None:
            self.logger.info(f"Editing bio field to: {bio}")
            # Clear and set bio field
            self._clear_and_set_field(self.edit_bio_field, bio, "Bio")
            edited_fields.append(f"Bio: '{bio}'")
            self.logger.info(f"✓ Updated bio to: {bio}")
        
        if location is not None:
            self.logger.info(f"Editing location field to: {location}")
            # Clear and set location field
            self._clear_and_set_field(self.edit_location_field, location, "Location")
            edited_fields.append(f"Location: '{location}'")
            self.logger.info(f"✓ Updated location to: {location}")
        
        self.logger.info(f"✓ Edited fields: {', '.join(edited_fields)}")
        return edited_fields

    def _clear_and_set_field(self, field_locator, new_value, field_name):
        """Helper method to clear and set text in a field"""
        try:
            # Method 1: Click field and use set_element_text
            field_element = self.get_element(field_locator)
            field_element.click()
            self.wait_for_content_to_load()
            
            # Try clearing with clear() method first
            field_element.clear()
            
            # Use set_element_text method from base page
            self.set_element_text(field_locator, new_value)
            
            # Verify the text was set
            updated_field = self.get_element(field_locator)
            current_text = updated_field.text or updated_field.get_attribute('text') or ''
            
            if current_text != new_value:
                self.logger.warning(f"Text verification failed for {field_name}. Expected: '{new_value}', Got: '{current_text}'")
                # Try alternative method
                self._alternative_text_input(field_locator, new_value, field_name)
            else:
                self.logger.info(f"✓ {field_name} field successfully updated and verified")
                
        except Exception as e:
            self.logger.error(f"✗ Failed to update {field_name} field: {e}")
            # Try alternative method as fallback
            self._alternative_text_input(field_locator, new_value, field_name)

    def _alternative_text_input(self, field_locator, new_value, field_name):
        """Alternative method for text input using direct element manipulation"""
        try:
            self.logger.info(f"Trying alternative text input for {field_name}")
            field_element = self.get_element(field_locator)
            
            # Click to focus
            field_element.click()
            
            # Select all text and replace
            from selenium.webdriver.common.keys import Keys
            field_element.send_keys(Keys.CONTROL + "a")
            field_element.send_keys(Keys.DELETE)
            
            # Type new value
            field_element.send_keys(new_value)
            
            self.logger.info(f"✓ Alternative text input completed for {field_name}")
            
        except Exception as e:
            self.logger.error(f"✗ Alternative text input failed for {field_name}: {e}")
            raise e

    def save_profile_changes(self):
        """Save profile changes and verify confirmation popup"""
        self.logger.info("💾 Saving profile changes...")
        
        # Click save button
        self.click_element(self.save_button)
        self.wait_for_content_to_load()
        
        # Verify save confirmation popup
        try:
            popup = self.get_element(self.profile_saved_popup)
            assert popup.is_displayed(), "Profile saved popup not displayed"
            self.logger.info("✓ Profile saved confirmation popup displayed")
            
            # Wait for popup to disappear or dismiss it
            self.wait_for_content_to_load()
            
        except Exception as e:
            self.logger.error(f"✗ Failed to verify save confirmation: {e}")
            raise AssertionError("Profile save confirmation not found")

    def verify_profile_changes(self, expected_name=None, expected_bio=None, expected_location=None):
        """Verify profile changes persist by re-opening edit profile"""
        self.logger.info("🔍 Verifying profile changes persist...")
        
        # Click edit profile again to verify changes
        self.click_element(self.edit_profile_button)
        self.wait_for_content_to_load()
        
        verification_results = []
        
        if expected_name is not None:
            name_field = self.get_element(self.edit_name_field)
            actual_name = name_field.text or name_field.get_attribute('text') or ''
            assert actual_name == expected_name, f"Name mismatch: expected '{expected_name}', got '{actual_name}'"
            verification_results.append(f"Name: '{actual_name}'")
            self.logger.info(f"✓ Name verified: {actual_name}")
        
        if expected_bio is not None:
            bio_field = self.get_element(self.edit_bio_field)
            actual_bio = bio_field.text or bio_field.get_attribute('text') or ''
            assert actual_bio == expected_bio, f"Bio mismatch: expected '{expected_bio}', got '{actual_bio}'"
            verification_results.append(f"Bio: '{actual_bio}'")
            self.logger.info(f"✓ Bio verified: {actual_bio}")
        
        if expected_location is not None:
            location_field = self.get_element(self.edit_location_field)
            actual_location = location_field.text or location_field.get_attribute('text') or ''
            assert actual_location == expected_location, f"Location mismatch: expected '{expected_location}', got '{actual_location}'"
            verification_results.append(f"Location: '{actual_location}'")
            self.logger.info(f"✓ Location verified: {actual_location}")
        
        self.logger.info(f"✅ All changes verified: {', '.join(verification_results)}")
        return verification_results

    def restore_profile_values(self, original_values):
        """Restore profile to original values"""
        self.logger.info("🔄 Restoring profile to original values...")
        
        # Edit fields back to original values
        self.edit_profile_fields(
            name=original_values.get('name'),
            bio=original_values.get('bio'),
            location=original_values.get('location')
        )
        
        # Save the restoration
        self.save_profile_changes()
        
        self.logger.info("✅ Profile restored to original state")

    def complete_edit_profile_workflow(self, home_page, test_name="Test User", test_bio="Test Bio", test_location="Test Location"):
        """Complete edit profile workflow with state restoration"""
        self.logger.info("🚀 Starting complete edit profile workflow...")
        
        # Step 1: Navigate to profile from sidebar
        self.navigate_to_profile_from_sidebar(home_page)
        
        # Step 2: Get current values for restoration
        original_values = self.get_current_profile_values()
        
        try:
            # Step 3: Edit profile fields
            edited_fields = self.edit_profile_fields(name=test_name, bio=test_bio, location=test_location)
            
            # Step 4: Save changes
            self.save_profile_changes()
            
            # Step 5: Verify changes persist
            verification_results = self.verify_profile_changes(test_name, test_bio, test_location)
            
            # Step 6: Restore original values
            self.restore_profile_values(original_values)
            
            workflow_results = {
                "original_values": original_values,
                "edited_fields": edited_fields,
                "verification_results": verification_results,
                "test_values": {"name": test_name, "bio": test_bio, "location": test_location},
                "workflow_completed": True
            }
            
            self.logger.info("✅ Edit profile workflow completed successfully with state restoration")
            return workflow_results
            
        except Exception as e:
            # Ensure restoration even if test fails
            self.logger.error(f"✗ Edit profile workflow failed: {e}")
            try:
                self.restore_profile_values(original_values)
                self.logger.info("✅ Profile restored despite test failure")
            except:
                self.logger.error("✗ Failed to restore profile after test failure")
            raise e
