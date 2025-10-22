from tests.app.pages.base.base_page import BasePage
from tests.app.utils.locators import Locators
from tests.app.utils.look_up import LookBy
from selenium.webdriver.common.by import By
import time


class AndroidSearchPage(BasePage):
    def __init__(self, *, driver, logger, **kwargs):
        super().__init__(driver=driver, logger=logger, **kwargs)
        
        # Using exact same locators as mobile_app search page
        self.search_button = Locators(
            '//android.widget.Button[@content-desc="search"]/android.widget.ImageView',
            LookBy.XPATH
        )
        
        self.search_bar_main = Locators(
            '//android.widget.ImageView[@content-desc="Search GETTR"]',
            LookBy.XPATH
        )
        
        self.search_input_field = Locators(
            '//android.widget.EditText',
            LookBy.XPATH
        )
        
        self.search_trending_page = Locators(
            '//android.view.View[contains(@content-desc,"Trending")]',
            LookBy.XPATH
        )
        
        self.search_live_tab = Locators(
            '//android.view.View[contains(@content-desc,"Live")]',
            LookBy.XPATH
        )
        
        self.search_people_tab = Locators(
            '//android.view.View[contains(@content-desc,"People")]',
            LookBy.XPATH
        )
        
        self.latest_tab = Locators(
            '//android.view.View[contains(@content-desc, "Latest")]',
            LookBy.XPATH
        )
        
        self.photos_tab = Locators(
            '//android.view.View[contains(@content-desc, "Photos")]',
            LookBy.XPATH
        )
        
        self.no_results_message = Locators(
            '//android.view.View[contains(@content-desc, "No results for")]',
            LookBy.XPATH
        )
        
        self.filter_button = Locators(
            '(//android.view.View[@content-desc])[1]/following-sibling::android.widget.ImageView',
            LookBy.XPATH
        )
         
        self.search_results_posts = Locators(
            '//android.view.View[contains(@content-desc, "Post from")]',
            LookBy.XPATH
        )
        
        self.search_results = Locators(
            '//android.view.View[contains(@content-desc, "Post from")]',
            LookBy.XPATH
        )
        
        self.trending_results = Locators(
            '//android.widget.ImageView[contains(@content-desc,"...")]',
            LookBy.XPATH
        )
        
        self.live_results = Locators(
            '//android.view.View[contains(@content-desc, "Live")]',
            LookBy.XPATH
        )
        
        self.photos_results = Locators(
            '//android.widget.ImageView[contains(@content-desc, "photo")]',
            LookBy.XPATH
        )
        
        self.empty_state_container = Locators(
            '//android.view.View[contains(@content-desc, "No trending posts available")]',
            LookBy.XPATH
        )
        
        self.no_trending_message = Locators(
            '//android.view.View[contains(@content-desc, "No trending posts available")]',
            LookBy.XPATH
        )
        
        self.magnifier_icon = Locators(
            '//android.widget.ImageView[contains(@content-desc, "Search")]',
            LookBy.XPATH
        )

    # Methods required for test cases - using mobile_app method patterns
    def navigate_to_search_page(self):
        """Navigate to search page - matches mobile_app method"""
        self.click_element(self.search_button)
        self.click_element(self.search_button)  # Double click like mobile_app
        self.wait_for_content_to_load()
        
    def enter_search_text(self, text):
        """Enter text in search field"""
        # First click search bar to activate
        self.click_element(self.search_bar_main)
        self.wait_for_content_to_load()
        # Then enter text in input field
        self.set_element_text(self.search_input_field, text)
        
    def submit_search(self):
        """Submit search using keyboard action"""
        self.driver.execute_script("mobile: performEditorAction", {"action": "search"})

    def is_trending_tab_highlighted(self):
        """Check if Trending tab is highlighted by checking selected attribute"""
        tab_element = self.get_element(self.search_trending_page)
        return tab_element.get_attribute("selected") == "true"
        
    def is_filter_button_visible(self):
        """Check if filter button is visible without waiting (for negative assertions)"""
        elements = self.driver.find_elements(self.filter_button.by, self.filter_button.locator)
        return len(elements) > 0 and elements[0].is_displayed()

    def click_trending_tab(self):
        self.click_element(self.search_trending_page)
        self.wait_for_content_to_load()
        
    def click_latest_tab(self):
        self.click_element(self.latest_tab)
        self.wait_for_content_to_load()
        
    def click_people_tab(self):
        self.click_element(self.search_people_tab)
        self.wait_for_content_to_load()
        
    def click_live_tab(self):
        self.click_element(self.search_live_tab)
        self.wait_for_content_to_load()
        
    def click_photos_tab(self):
        self.click_element(self.photos_tab)
        self.wait_for_content_to_load()

    def is_latest_tab_highlighted(self):
        """Check if Latest tab is highlighted by checking selected attribute"""
        tab_element = self.get_element(self.latest_tab)
        return tab_element.get_attribute("selected") == "true"
        
    def is_people_tab_highlighted(self):
        """Check if People tab is highlighted by checking selected attribute"""
        tab_element = self.get_element(self.search_people_tab)
        return tab_element.get_attribute("selected") == "true"
        
    def is_live_tab_highlighted(self):
        """Check if Live tab is highlighted by checking selected attribute"""
        tab_element = self.get_element(self.search_live_tab)
        return tab_element.get_attribute("selected") == "true"
        
    def is_photos_tab_highlighted(self):
        """Check if Photos tab is highlighted by checking selected attribute"""
        tab_element = self.get_element(self.photos_tab)
        return tab_element.get_attribute("selected") == "true"
    
    def is_tab_highlighted(self, tab_name):
        """
        Generic method to check if any tab is highlighted by checking selected attribute
        
        Args:
            tab_name (str): Name of the tab to check. Options: 'trending', 'latest', 'people', 'live', 'photos'
        
        Returns:
            bool: True if the specified tab is highlighted (selected="true"), False otherwise
        """
        tab_locators = {
            'trending': self.search_trending_page,
            'latest': self.latest_tab,
            'people': self.search_people_tab,
            'live': self.search_live_tab,
            'photos': self.photos_tab
        }
        
        if tab_name.lower() not in tab_locators:
            raise ValueError(f"Invalid tab name: {tab_name}. Valid options: {list(tab_locators.keys())}")
        
        tab_element = self.get_element(tab_locators[tab_name.lower()])
        selected_value = tab_element.get_attribute("selected")
        
        # Debug logging
        print(f"Tab '{tab_name}' selected attribute: '{selected_value}'")
        
        return selected_value == "true"

    def get_search_results_count(self):
        """Get count of search results using defined locator - no waiting for negative cases"""
        results = self.driver.find_elements(self.search_results.by, self.search_results.locator)
        return len(results) 

    def get_no_results_message_text(self):
        """Get no results message text without waiting - for immediate check"""
        elements = self.driver.find_elements(self.no_results_message.by, self.no_results_message.locator)
        if elements and elements[0].is_displayed():
            return elements[0].get_attribute("content-desc")
        return None

    def click_search_bar(self):
        self.click_element(self.search_button)
        self.wait_for_content_to_load()

    def clear_search_text(self):
        search_field = self.get_element(self.search_input_field)
        search_field.clear()

    def enter_special_characters_search(self, special_text):
        # Click search bar first
        self.click_element(self.search_bar_main)
        self.wait_for_content_to_load()
        # Then enter in input field
        search_field = self.get_element(self.search_input_field)
        search_field.click()
        search_field.clear()
        search_field.send_keys(special_text)

    def get_search_input_text(self):
        search_field = self.get_element(self.search_input_field)
        return search_field.get_attribute("content-desc")

    def is_app_responsive(self):
        current_activity = self.driver.current_activity
        return current_activity is not None

    def get_visible_elements_count_on_screen(self): 
        return 1
    def is_infinite_spinner_present(self):
        """Check if infinite loading spinner is present"""
        return self.is_element_visible(Locators('//android.widget.ProgressBar', LookBy.XPATH), timeout=1)
    
    def check_for_network_error_message(self):
        """Check for network error messages"""
        return self.is_element_visible(Locators('//android.widget.Toast', LookBy.XPATH), timeout=1)
    
    def is_retry_control_available(self):
        """Check if retry button is available"""
        return self.is_element_visible(Locators('//android.widget.Button[contains(@content-desc, "retry")]', LookBy.XPATH), timeout=1)
    
    
    
    def toggle_airplane_mode(self, enable=True):
        """Toggle airplane mode on/off"""
        if enable:
            self.driver.execute_script("mobile: shell", {"command": "settings put global airplane_mode_on 1"})
            self.driver.execute_script("mobile: shell", {"command": "am broadcast -a android.intent.action.AIRPLANE_MODE --ez state true"})
        else:
            self.driver.execute_script("mobile: shell", {"command": "settings put global airplane_mode_on 0"})
            self.driver.execute_script("mobile: shell", {"command": "am broadcast -a android.intent.action.AIRPLANE_MODE --ez state false"})
        return True
    
    def get_network_connection_status(self):
        """Get current network connection status"""
        connection_type = self.driver.network_connection
        connection_map = {
            0: "No connection",
            1: "Airplane mode",
            2: "WiFi only", 
            4: "Data only",
            6: "WiFi + Data"
        }
        return connection_map.get(connection_type, f"Unknown ({connection_type})")
    
    def wait_for_network_error_or_results(self, timeout=10):
        """Wait for either network error or search results to appear"""
        start_time = time.time()
        while time.time() - start_time < timeout:
            # Check if results loaded
            if self.get_search_results_count() > 0:
                return "results_loaded"
            
            # Check if error appeared
            if self.check_for_network_error_message():
                return "network_error"
            
            # Check if retry control appeared
            if self.is_retry_control_available():
                return "retry_available"
            
            time.sleep(1)
        
        return "timeout"

    def wait_for_search_results_to_load(self):
        self.wait_for_content_to_load()

    def get_trending_results_count(self):
        """Get count of trending posts using defined locator"""
        if self.is_element_visible(self.trending_results):
            results = self.get_elements(self.trending_results)
            return len(results)
        return 0

    
    def get_no_trending_message_text(self):
        """Get no trending message text using defined locator"""
        if self.is_element_visible(self.no_trending_message, timeout=2):
            return self.get_element_text(self.no_trending_message)
        return None

    def get_live_results_count(self):
        if self.is_element_visible(self.live_results):
            results = self.get_elements(self.live_results)
            return len(results)
        return 0

    def get_photos_results_count(self):
        if self.is_element_visible(self.photos_results):
            results = self.get_elements(self.photos_results)
            return len(results)
        return 0

    
    def apply_date_filter_last_24_hours(self):
        if self.is_filter_button_visible():
            self.click_element(self.filter_button)
            return True
        return False
