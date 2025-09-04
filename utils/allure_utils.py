import allure
import os
from datetime import datetime
from typing import Optional, Any
import logging

class AllureUtils:
    """
    Utility class for Allure reporting functionality
    """
    
    def __init__(self):
        self.logger = logging.getLogger(__name__)
    
    @staticmethod
    def add_step(step_name: str, step_description: str = ""):
        """
        Add a step to Allure report
        :param step_name: Name of the step
        :param step_description: Description of the step
        """
        with allure.step(f"{step_name}: {step_description}" if step_description else step_name):
            pass

    @staticmethod
    def add_parameter(name: str, value: Any):
        """
        Add parameter to the current test
        :param name: Parameter name
        :param value: Parameter value
        """
        allure.dynamic.parameter(name, str(value))
    
    @staticmethod
    def add_attachment(file_path: str, name: str = None, attachment_type: str = None):
        """
        Add attachment to the current test
        :param file_path: Path to the file
        :param name: Attachment name
        :param attachment_type: Type of attachment
        """
        if os.path.exists(file_path):
            with open(file_path, 'rb') as file:
                allure.attach(
                    file.read(),
                    name=name or os.path.basename(file_path),
                    attachment_type=attachment_type or allure.attachment_type.TEXT
                )

    @staticmethod
    def add_page_source(driver, name: str = "Page Source"):
        """
        Add page source to the current test
        :param driver: WebDriver instance
        :param name: Page source name
        """
        try:
            page_source = driver.page_source
            # Use TEXT attachment type instead of XML to avoid parsing issues
            allure.attach(
                page_source,
                name=name,
                attachment_type=allure.attachment_type.TEXT
            )
        except Exception as e:
            logging.getLogger(__name__).warning(f"Failed to add page source: {e}")
    
    @staticmethod
    def add_browser_logs(driver, name: str = "Browser Logs"):
        """
        Add browser logs to the current test
        :param driver: WebDriver instance
        :param name: Browser logs name
        """
        try:
            logs = driver.get_log('browser')
            log_content = "\n".join([f"{log['timestamp']} - {log['level']}: {log['message']}" for log in logs])
            allure.attach(
                log_content,
                name=name,
                attachment_type=allure.attachment_type.TEXT
            )
        except Exception as e:
            logging.getLogger(__name__).warning(f"Failed to add browser logs: {e}")
