from selenium.webdriver.common.by import By
from .base_page import BasePage


class HomePage(BasePage):
    """
    Page object for Amazon home page - Account creation only
    """
        
    def __init__(self, driver):
        super().__init__(driver)
        self.url = "https://www.amazon.com"
    
    def navigate_to_home_page(self) -> None:
        """
        Navigate to Amazon home page
        :return: None
        """
        self.driver.get(self.url)
        self.wait_for_page_load()

        if self.is_element_present((By.XPATH, "//a[contains(text(), 'Your Account')]")):
            self.logger.info("Your Account button is present")
            self.click_element((By.XPATH, "//a[contains(text(), 'Your Account')]"))
            self.logger.info("Clicked 'Your Account' link")
            self.wait_for_page_load()
        self.logger.info("Navigated to Amazon home page")
    
    def click_start_here_link(self) -> None:
        """
        Hover over account list and click 'Start here' link for new customers
        :return: None
        """
        self.hover_over_element((By.ID, "nav-link-accountList"))
        self.click_element((By.XPATH, "//a[contains(text(), 'Start here')]"))
        self.logger.info("Clicked 'Start here' link")
