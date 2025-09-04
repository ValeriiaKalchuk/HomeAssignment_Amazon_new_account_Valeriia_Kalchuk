#  This file contains the base test class that contains common methods for 
# tests executions configurations

import datetime
import logging
from contextlib import contextmanager
from flows.flows import Flows
from utils.driver_manager import DriverManager
from utils.allure_utils import AllureUtils
import os
from faker import Faker
fake = Faker()

SCREENSHOT_DIR = "screenshots"
REPORT_DIR = "reports"
ALLURE_RESULTS_DIR = "allure-results"


class ExecutionBase:
    """
    Base execution class that contains common methods for tests executions configurations
    """ 

    def __init__(self):
        self.SCREENSHOT_DIR = SCREENSHOT_DIR
        self.REPORT_DIR = REPORT_DIR
        self.ALLURE_RESULTS_DIR = ALLURE_RESULTS_DIR
        self.create_directories()
        self.configure_logging()
        self.driver_manager = DriverManager(headless=False)
        self.driver = self.driver_manager.get_driver()
        self.flows = Flows(self.driver)
        self.allure_utils = AllureUtils()


    @contextmanager
    def setup(self):
        """
        Setup and teardown for each test - automatically used by all test methods
        """
        self.logger = logging.getLogger(__name__)

        yield self
        
        self.logger.info("Test completed")
        
        self.take_screenshots("test_completed")
        self.add_test_artifacts_to_allure()

        self.driver_manager.quit_driver()

    def take_screenshots(self, name):
        """
        Take screenshots
        :param name: name of the screenshot
        :return: None
        """
        timestamp = datetime.datetime.now().strftime("%Y%m%d_%H%M%S")
        screenshot_path = f"{self.SCREENSHOT_DIR}/{name}_{timestamp}.png"
        self.driver.save_screenshot(screenshot_path)
        self.logger.info(f"Screenshot saved: {screenshot_path}")
        return screenshot_path

    def add_test_artifacts_to_allure(self):
        """
        Add test artifacts (screenshots, logs, page source) to Allure report
        """
        try:
            screenshot_files = [f for f in os.listdir(self.SCREENSHOT_DIR) if f.endswith('.png')]
            if screenshot_files:
                latest_screenshot = max(screenshot_files, key=lambda x: os.path.getctime(os.path.join(self.SCREENSHOT_DIR, x)))
                screenshot_path = os.path.join(self.SCREENSHOT_DIR, latest_screenshot)
                self.allure_utils.add_attachment(screenshot_path, "Final Screenshot", "image/png")
            
            self.allure_utils.add_page_source(self.driver, "Final Page Source")
            
            self.allure_utils.add_browser_logs(self.driver, "Browser Console Logs")
            
            if os.path.exists('test_execution.log'):
                self.allure_utils.add_attachment('test_execution.log', "Test Execution Log")
                
        except Exception as e:
            self.logger.warning(f"Failed to add artifacts to Allure: {e}")

    def configure_logging(self) -> None:
        """
        Configure logging for the entire process.
        """
        for handler in logging.getLogger().handlers[:]:
            logging.getLogger().removeHandler(handler)
        
        logging.basicConfig(
            level=logging.INFO,
            format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
            handlers=[
                logging.FileHandler('test_execution.log'),
                logging.StreamHandler()
            ]
        )
    
    def print_message(self, message):
        """
        Print message and add to Allure step
        :return: None
        """
        self.logger.info(message)
        self.allure_utils.add_step("Test Step", message)

        
    def create_directories(self) -> None:
        """
        Create necessary directories for test execution
        :return: None
        """
        directories = [self.SCREENSHOT_DIR, self.REPORT_DIR, self.ALLURE_RESULTS_DIR]
        for directory in directories:
            if not os.path.exists(directory):
                os.makedirs(directory)
