# This file contains the main flows for the test cases

import time
import logging
from selenium.webdriver.remote.webdriver import WebDriver
from pages.home_page import HomePage
from pages.registration_page import RegistrationPage

class Flows:
    """
    Class with main flows for the test cases
    """
    
    def __init__(self, driver: WebDriver):
        self.home_page = HomePage(driver)
        self.registration_page = RegistrationPage(driver)
        self.logger = logging.getLogger(__name__)
    
    def get_to_the_step_of_new_account_creation(self, email: str) -> None:
        """
        Get to the step of new account creation 
        :param email: email to use for the test
        :return: None
        """
        self.logger.info("Navigating to Amazon home page")
        self.home_page.navigate_to_home_page()
        self.logger.info("Hovering over sign in button and clicking 'Start here'")
        self.home_page.click_start_here_link()
        self.logger.info("Entering valid email")
        self.registration_page.enter_email(email)
        self.logger.info("Clicking 'Continue' button")
        self.registration_page.click_continue()
        self.logger.info("Checking if on 'new to Amazon' page and proceeding")
        if self.registration_page.is_new_to_amazon_page():
            self.logger.info("Clicking 'Proceed to create account' button")
            self.registration_page.click_proceed_to_create_account()
    
    def fill_out_new_account_details(self, alias_name: str, password: str) -> None:
        """
        Fill out new account details
        :param alias_name: alias name to use for the test
        :param password: password to use for the test   
        :return: None
        """
        self.logger.info("Entering alias name")
        self.registration_page.enter_alias_name(alias_name)
        self.logger.info("Entering strong password in both fields")
        self.registration_page.enter_password(password)
        self.registration_page.reenter_password(password)
        self.logger.info("Clicking 'Verify email' button")
        self.registration_page.click_verify_email()

    def enter_security_code(self, security_code: str) -> None:
        """
        Enter security code (OTP)
        :param security_code: security code to enter
        :return: None
        """
        self.logger.info("Entering security code (OTP)")
        self.registration_page.enter_security_code(security_code)
        self.logger.info("Sleeping for 3 seconds before proceeding")
        time.sleep(3)
        self.logger.info("Clicking 'Create your Amazon account' button")
        self.registration_page.click_security_code_verify_button()
    
    def verify_new_account_creation(self) -> str:
        """
        Verify account creation
        :return: current step in registration process
        """
        self.logger.info("Verifying account creation")
        time.sleep(3)
        current_step = self.registration_page.get_current_step()
        self.logger.info(f"Current registration step: {current_step}")
        return current_step
    
    def is_captcha_present(self) -> bool:
        """
        Check if CAPTCHA is present on the page
        :return: True if CAPTCHA is present, False otherwise
        """
        return self.registration_page.is_captcha_present()
