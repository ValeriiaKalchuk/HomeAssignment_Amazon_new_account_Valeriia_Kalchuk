# This file contains the test class for Amazon account creation
from time import sleep
import pytest
import allure
from selenium.common.exceptions import TimeoutException
from execution_base import ExecutionBase
from utils.fake_data_manager import FakeDataManager


@pytest.fixture
def test():
    """
    Fixture to provide test execution setup and teardown
    """
    execution = ExecutionBase()
    with execution.setup():
        yield execution


@allure.feature("Account Registration")
@allure.story("Happy Flow Registration")
@allure.severity(allure.severity_level.NORMAL)
def test_amazon_account_creation_happy_flow_tc_001(test):
    """
    Test: Amazon Account Creation - happy flow, test case TC-001
    """
    test_case_id = "TC-001"
    
    with allure.step(f"Starting test case {test_case_id}"):
        test.print_message(f"=== TEST START: Amazon account creation test {test_case_id} ===")

    with allure.step("Navigate to Amazon and start account creation"):

        fake_data = FakeDataManager()
        email = fake_data.get_alias_email()
        name = fake_data.get_alias_name()
        password = fake_data.get_fake_password()
        security_code = fake_data.get_security_code()

        test.print_message("About to navigate to Amazon and start account creation...")
        test.flows.get_to_the_step_of_new_account_creation(email)
        test.flows.fill_out_new_account_details(name, password)

    with allure.step("Check for CAPTCHA and handle if present"):
        test.print_message("Sleeping for 3 seconds before checking for CAPTCHA")
        sleep(3)
        if test.flows.is_captcha_present():
            test.print_message("CAPTCHA detected!")
            allure.attach(
                "CAPTCHA detected during test execution",
                "CAPTCHA Detection",
                allure.attachment_type.TEXT
            )
            pytest.fail("Can not proceed with the test: reached CAPTCHA step")
        
    with allure.step("Enter security code and verify account creation"):
        test.flows.enter_security_code(security_code)
        current_step = test.flows.verify_new_account_creation()
        
        allure.attach(
            f"Current registration step: {current_step}",
            "Registration Step",
            allure.attachment_type.TEXT
        )
        
        assert current_step == "account_created", \
            f"Account creation failed, current step: {current_step}"
    
    with allure.step("Test completion"):
        test.print_message("=== TEST COMPLETED ===")


@allure.feature("Account Registration")
@allure.story("Negative Flow - Existing Email")
@allure.severity(allure.severity_level.NORMAL)
def test_amazon_account_creation_with_existing_email_tc_003(test):
    """
    Test: Amazon Account Creation with existing email - negative flow, test case TC-003
    """
    test_case_id = "TC-003"
    
    with allure.step(f"Starting test case {test_case_id}"):
        test.print_message(f"=== TEST START: Amazon account creation" \
                                     f"with existing email test {test_case_id} ===")

    with allure.step("Navigate to Amazon and start account creation with existing email"):
        test.print_message("About to navigate to Amazon and start account creation...")
        
        fake_data = FakeDataManager()
        email = fake_data.get_alias_email()
        name = fake_data.get_alias_name()
        password = fake_data.get_fake_password()
        security_code = fake_data.get_security_code()

        test.flows.get_to_the_step_of_new_account_creation(email)
        
        existing_email = "valeriia.kalchuk@gmail.com"
        test.allure_utils.add_parameter("Existing Email", existing_email)
        test.flows.registration_page.enter_filled_email_field(existing_email)
        test.flows.fill_out_new_account_details(name, password)
        test.flows.registration_page.click_continue()
    
    with allure.step("Verify error message for existing email"):
        try:
            error_present = test.flows.registration_page.is_error_otp_message_present()
            allure.attach(
                f"Error message present: {error_present}",
                "Error Message Check",
                allure.attachment_type.TEXT
            )
            
            assert error_present == True, \
                "Error of existing email not found"
                
        except TimeoutException:
            allure.attach(
                "TimeoutException occurred while checking for error message",
                "Error Check Exception",
                allure.attachment_type.TEXT
            )
            pytest.fail("Error of existing email not found")
    
    with allure.step("Test completion"):
        test.print_message("Error of existing email found")
        test.print_message("=== TEST COMPLETED ===")
