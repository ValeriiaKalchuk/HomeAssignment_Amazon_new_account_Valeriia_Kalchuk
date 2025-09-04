# This file contains the fake data manager for the test cases
from utils.allure_utils import AllureUtils
from faker import Faker

class FakeDataManager:
    """
    Generate fake data for testing
    """
    def __init__(self):
        self.allure_utils = AllureUtils()
        self.fake = Faker()

    def get_alias_email(self) -> str:
        """
        Generate an alias email for testing
        :return: str
        """
        email = f"{self.get_alias_name() + self.fake.numerify(text='####')}@gmail.com"
        self.allure_utils.add_parameter("Generated Email", email)
        return email

    def get_fake_password(self) -> str:
        """
        Generate a fake password for testing
        :return: str
        """
        password = self.fake.password()
        self.allure_utils.add_parameter("Generated Password", "***" + password[-3:] if len(password) > 3 else "***")
        return password
       
    def get_alias_name(self) -> str:
        """
        Generate an alias name for testing
        :return: str
        """
        name = self.fake.name()
        self.allure_utils.add_parameter("Generated Name", name)
        return name
    
    def get_security_code(self) -> str:
        """
        Generate a 6-digit security code (simulated OTP)
        :return: str
        """
        code = self.fake.numerify(text='######')
        self.allure_utils.add_parameter("Generated Security Code", code)
        return code