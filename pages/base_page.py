# This file contains the base page class that contains common methods for 
# all page objects and includes explicit waits, element interactions,
# error handling and logging

from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException
from selenium.webdriver.common.action_chains import ActionChains
from selenium.webdriver.remote.webelement import WebElement
import logging

from exceptions import ElementNotClickableError, ElementNotFoundError, ElementNotVisibleError, PageLoadTimeoutError

class BasePage:
    """
    Base page class that contains common methods for all page objects
    """
    
    def __init__(self, driver):
        """
        Initialize the base page class
        :param driver: WebDriver instance
        :return: None
        """
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)
        self.actions = ActionChains(driver)
        self.logger = logging.getLogger(__name__)
    
    def find_element(self, locator, timeout=30) -> WebElement:
        """
        Find element with and without explicit wait
        :param locator: locator of the element
        :param timeout: timeout in seconds, default is 30 seconds
        :return: WebElement
        :raises: ElementNotFoundError if element is not found
        """
        try:
            self.logger.info(f"Finding element with locator {locator}")
            return WebDriverWait(self.driver, timeout).until(
                EC.presence_of_element_located(locator)
            )
        except TimeoutException:
            raise ElementNotFoundError(locator, timeout)
    
    def click_element(self, locator, timeout=30) -> None:
        """
        Click element with explicit wait
        :param locator: locator of the element
        :param timeout: timeout in seconds, default is 30 seconds
        :return: None
        :raises: ElementNotClickableError if element is not clickable
        """
        try:
            element = WebDriverWait(self.driver, timeout).until(
                EC.element_to_be_clickable(locator)
            )
            element.click()
            self.logger.info(f"Clicked element with locator {locator}")
        except TimeoutException:
            raise ElementNotClickableError(locator, timeout)
    
    def send_keys(self, locator, text, timeout=30) -> None:
        """
        Send keys to element with explicit wait
        :param locator: locator of the element
        :param text: text to send
        :param timeout: timeout in seconds, default is 30 seconds
        :return: None
        :raises: ElementNotVisibleError if element is not visible
        """
        try:
            element = WebDriverWait(self.driver, timeout).until(
                EC.presence_of_element_located(locator)
            )
            element.clear()
            element.send_keys(text)
            self.logger.info(f"Sent keys to element with locator {locator}")
        except TimeoutException:
            raise ElementNotVisibleError(locator, timeout)
    
    def get_text(self, locator, timeout=30) -> str:
        """
        Get text from element with explicit wait
        :param locator: locator of the element
        :param timeout: timeout in seconds, default is 30 seconds
        :return: text of the element
        :raises: ElementNotVisibleError if element is not visible
        """
        try:
            element = WebDriverWait(self.driver, timeout).until(
                EC.presence_of_element_located(locator)
            )
            self.logger.info(f"Got text from element with locator {locator}")
            return element.text
        except TimeoutException:
            raise ElementNotVisibleError(locator, timeout)   
    
    def is_element_present(self, locator, timeout=30) -> bool:
        """
        Check if element is present
        :param locator: locator of the element
        :param timeout: timeout in seconds, default is 30 seconds
        :return: True if element is present, False otherwise
        :raises: ElementNotVisibleError if element is not visible
        """
        try:
            WebDriverWait(self.driver, timeout).until(
                EC.presence_of_element_located(locator)
            )
            return True
        except TimeoutException:
            return False
    
    def wait_for_page_load(self, timeout=30) -> None:
        """
        Wait for page to load completely
        :param timeout: timeout in seconds, default is 30 seconds
        :return: None
        :raises: PageLoadTimeoutError if page load timeout occurs
        """
        try:
            WebDriverWait(self.driver, 30).until(
                lambda driver: driver.execute_script("return document.readyState") == "complete"
            )
        except TimeoutException:
            raise PageLoadTimeoutError(timeout)
        self.logger.info(f"Page loaded successfully")
    
    def hover_over_element(self, locator) -> None:
        """
        Hover over element
        :param locator: locator of the element
        :return: None
        :raises: ElementNotVisibleError if element is not visible
        """
        element = self.find_element(locator)
        self.actions.move_to_element(element).perform()
        self.logger.info(f"Hovered over element with locator {locator}")
