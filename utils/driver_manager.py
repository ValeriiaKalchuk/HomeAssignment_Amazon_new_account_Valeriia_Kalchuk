from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
from webdriver_manager.chrome import ChromeDriverManager

class DriverManager:
    """
    Simplified WebDriver manager for Chrome browser automation
    """
    
    def __init__(self, headless=False):
        """
        Initialize DriverManager
        :param headless: run browser in headless mode
        """
        self.headless = headless
        self.driver = None
    
    def get_driver(self):
        """
        Get configured Chrome WebDriver instance
        :return: WebDriver instance
        """
        chrome_options = Options()
        
        if self.headless:
            chrome_options.add_argument("--headless")
        
        # Essential Chrome options for stability
        chrome_options.add_argument("--no-sandbox")
        chrome_options.add_argument("--disable-dev-shm-usage")
        chrome_options.add_argument("--window-size=1920,1080")
        
        # Set up Chrome service with automatic driver management
        service = Service(ChromeDriverManager().install())
        
        # Create driver
        self.driver = webdriver.Chrome(service=service, options=chrome_options)
        self.driver.maximize_window()
        
        return self.driver
    
    def quit_driver(self):
        """Quit the WebDriver instance"""
        if self.driver:
            self.driver.quit()
