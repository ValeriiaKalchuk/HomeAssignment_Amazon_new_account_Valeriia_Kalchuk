# This file contains the custom exceptions for the project

class ElementNotFoundError(Exception):
    """
    Raised when an element is not found
    """
    def __init__(self, locator, timeout):
        self.locator = locator
        self.timeout = timeout
        super().__init__(f"Element with locator {locator} not found within {timeout} seconds")

class ElementNotClickableError(Exception):
    """
    Raised when an element is not clickable
    """
    def __init__(self, locator, timeout):
        self.locator = locator
        self.timeout = timeout
        super().__init__(f"Element with locator {locator} not clickable within {timeout} seconds")

class ElementNotVisibleError(Exception):
    """
    Raised when an element is not visible
    """
    def __init__(self, locator, timeout):
        self.locator = locator
        self.timeout = timeout
        super().__init__(f"Element with locator {locator} not visible within {timeout} seconds")

class PageLoadTimeoutError(Exception):
    """
    Raised when a page load timeout occurs
    """
    def __init__(self, timeout):
        self.timeout = timeout
        super().__init__(f"Page load timeout occurred within {timeout} seconds")
