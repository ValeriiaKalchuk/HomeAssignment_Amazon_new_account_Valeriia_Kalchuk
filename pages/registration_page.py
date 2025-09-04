from time import sleep
from selenium.webdriver.common.by import By
from .base_page import BasePage

class RegistrationPage(BasePage):
    """
    Page object for Amazon account registration page
    """
    
    # Locators
    EMAIL_FIELD = (By.ID, "ap_email_login")
    FILLED_EMAIL_FIELD = (By.ID, "ap_email")
    CONTINUE_BUTTON = (By.ID, "continue")
    PROCEED_TO_CREATE_ACCOUNT_BUTTON = (By.CSS_SELECTOR, "input.a-button-input[type='submit']")
    ALIAS_NAME_FIELD = (By.ID, "ap_customer_name")
    PASSWORD_FIELD = (By.ID, "ap_password")
    REENTER_PASSWORD_FIELD = (By.ID, "ap_password_check")
    VERIFY_EMAIL_BUTTON = (By.ID, "continue")
    SECURITY_CODE_FIELD = (By.ID, "cvf-input-code")
    CREATE_ACCOUNT_BUTTON = (By.ID, "auth-verify-button")
    NEW_TO_AMAZON_MESSAGE = (By.XPATH, "//h1[contains(text(), 'Looks like you')]")
    ACCOUNT_CREATED_MESSAGE = (By.XPATH, "//h1[contains(text(), 'Account created')]")
    ERROR_MESSAGE = (By.CLASS_NAME, "a-alert-content")
    CAPTCHA_ELEMENT = (By.ID, "captcha-container")
    SECURITY_CODE_VERIFY_BUTTON = (By.ID, "cvf-submit-otp-button")
    ERROR_OTP_MESSAGE = (By.XPATH, "//div[contains(@class, 'a-alert-content') and contains(text(), 'already an account')]")
    
    def __init__(self, driver):
        super().__init__(driver)
    
    def enter_email(self, email: str) -> None:
        """
        Enter email address
        :param email: email to enter
        :return: None
        """
        self.wait_for_page_load()
        self.logger.info(f"Attempting to enter email: {email}")
        self.send_keys(self.EMAIL_FIELD, email)
        self.logger.info(f"Entered email: {email}")

    def clear_email_field(self) -> None:
        """
        Find the email input field and clear its text.
        :return: None
        """
        email_element = self.find_element(self.FILLED_EMAIL_FIELD)
        email_element.clear()
        self.logger.info("Cleared the email input field")

    def enter_filled_email_field(self, email: str) -> None:
        """
        Enter filled email address
        :param email: email to enter
        :return: None
        """
        self.clear_email_field()
        sleep(2)
        self.send_keys(self.FILLED_EMAIL_FIELD, email)


    def clear_filled_email_field(self) -> None:
        """
        Clear email field
        :return: None
        """
        self.find_element(self.FILLED_EMAIL_FIELD).clear()
        self.logger.info("Cleared filled email field")

    def click_continue(self) -> None:
        """
        Click continue button after entering email
        :return: None
        """
        self.click_element(self.CONTINUE_BUTTON)
        self.logger.info("Clicked continue button")
    
    def is_new_to_amazon_page(self) -> bool:
        """
        Check if we're on the 'new to Amazon' page
        :return: True if we're on the 'new to Amazon' page, False otherwise
        """
        return self.is_element_present(self.NEW_TO_AMAZON_MESSAGE)
    
    def click_proceed_to_create_account(self) -> None:
        """
        Click 'Proceed to create account' button
        :return: None
        """
        self.click_element(self.PROCEED_TO_CREATE_ACCOUNT_BUTTON)
        self.logger.info("Clicked 'Proceed to create account' button")
    
    def enter_alias_name(self, alias_name: str) -> None:
        """
        Enter alias name
        :param alias_name: alias name to enter
        :param alias_name: alias name to enter
        :return: None
        """
        self.send_keys(self.ALIAS_NAME_FIELD, alias_name)
        self.logger.info(f"Entered alias name: {alias_name}")
    
    def enter_password(self, password: str) -> None:
        """
        Enter password
        :param password: password to enter
        :return: None
        """
        self.send_keys(self.PASSWORD_FIELD, password)
        self.logger.info("Entered password")
    
    def reenter_password(self, password: str) -> None:
        """
        Re-enter password
        :param password: password to re-enter
        :return: None
        """
        self.send_keys(self.REENTER_PASSWORD_FIELD, password)
        self.logger.info("Re-entered password")
    
    def click_verify_email(self) -> None:
        """
        Click verify email button
        :return: None
        """
        self.click_element(self.VERIFY_EMAIL_BUTTON)
        self.logger.info("Clicked verify email button")
    
    def enter_security_code(self, security_code: str) -> None:
        """
        Enter security code/OTP
        :param security_code: security code to enter
        :return: None
        """
        self.send_keys(self.SECURITY_CODE_FIELD, security_code)
        self.logger.info("Entered security code")

    def click_security_code_verify_button(self) -> None:
        """
        Click security code verify button
        :return: None
        """
        self.click_element(self.SECURITY_CODE_VERIFY_BUTTON)
        self.logger.info("Clicked security code verify button")
    
    def click_create_account(self):
        """
        Click create account button
        """
        self.click_element(self.CREATE_ACCOUNT_BUTTON)
        self.logger.info("Clicked create account button")
    
    def is_account_created(self):
        """
        Check if account was successfully created
        """
        return self.is_element_present(self.ACCOUNT_CREATED_MESSAGE)
    
    def get_error_message(self):
        """
        Get error message if present
        """
        try:
            return self.get_text(self.ERROR_MESSAGE)
        except:
            return None
    
    def get_current_step(self):
        """
        Get current step in registration process
        :return: current step in registration process
        """
        if self.is_element_present(self.EMAIL_FIELD):
            return "email_input"
        elif self.is_new_to_amazon_page():
            return "new_to_amazon"
        elif self.is_element_present(self.ALIAS_NAME_FIELD):
            return "account_details"
        elif self.is_element_present(self.SECURITY_CODE_FIELD):
            return "security_code"
        elif self.is_account_created():
            return "account_created"
        else:
            return "unknown"
    
    def is_captcha_present(self) -> bool:
        """
        Check if CAPTCHA is present on the page
        :return: True if CAPTCHA is present, False otherwise
        """
        return self.is_element_present(self.CAPTCHA_ELEMENT) 
    
    def is_error_otp_message_present(self) -> bool:
        """
        Check if error OTP message is present on the page
        :return: True if error OTP message is present, False otherwise
        """
        return self.is_element_present(self.ERROR_OTP_MESSAGE)
