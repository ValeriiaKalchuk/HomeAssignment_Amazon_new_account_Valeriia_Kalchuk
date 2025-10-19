# Amazon Account Creation Test Automation

This project contains automated **UI tests** for Amazon account creation flows using **Selenium WebDriver** and **Python** with Page Object Model (POM) design pattern and **Allure** reporting.

## Project Structure

```
├── pages/                     # Page Object classes
│   ├── __init__.py
│   ├── base_page.py          # Base page with common methods
│   ├── home_page.py          # Amazon home page (account creation only)
│   └── registration_page.py  # Account registration page
├── tests/                    # Test cases
│   ├── __init__.py
│   └── test_new_account.py   # Test cases with Allure reporting
├── flows/                    # Test flows
│   ├── __init__.py
│   └── flows.py             # Test flow orchestration
├── utils/                    # Utility classes
│   ├── __init__.py
│   ├── driver_manager.py     # Chrome WebDriver management
│   ├── allure_utils.py      # Allure reporting utilities
│   └── fake_data_manager.py # Fake data generation for tests
├── execution_base.py         # Base execution class with setup/teardown
├── requirements.txt          # Python dependencies
├── pytest.ini              # Pytest configuration
├── allure.properties        # Allure configuration
├── run_tests.bat           # Windows batch file for test execution
├── execute_and_create_report.bat # Batch file for execution and report generation
├── open_report.bat         # Batch file to open Allure report
├── exceptions.py           # Custom exception handling
├── test_execution.log      # Test execution logs
├── screenshots/            # Test screenshots directory
├── reports/                # Test reports directory
├── allure-results/         # Allure results directory
├── allure-report/          # Allure HTML report directory
└── README.md               # This file
```


## Prerequisites

- Python 3.7 or higher
- Chrome browser
- Internet connection

## Installation

1. **Clone or download the project**

2. **Install Allure command line tool:**

   **Windows (using Scoop):**
   ```bash
   scoop install allure
   ```

   **macOS (using Homebrew):**
   ```bash
   brew install allure
   ```

   **Linux (Ubuntu/Debian):**
   ```bash
   sudo apt-add-repository ppa:qameta/allure
   sudo apt-get update
   sudo apt-get install allure
   ```

   **Alternative (using npm):**
   ```bash
   npm install -g allure-commandline
   ```

## Notes
There are 2 tests implemented. The first test will always fail by design for the sake of reporting tool usage reflection and due to limitatation of free tools available to solve captcha and fake OTP code usage.
In a real world project I would have implemented creation of real emails in order to receive OTP codes to be used in the user creation flow, and utilize a paid service to solve compllex captchas (the ones that Amazon is using).

## Running Tests

### Method 1: Using the provided batch files (Windows - Recommended)
```bash
Run run_tests.bat file

This will install all needed dependencies, execute tests with an allure report open when the execution is accomplished .
```

### Method 2: Using pytest directly
```bash
# Run all tests with Allure
pytest --alluredir=allure-results --clean-alluredir -v

# Run specific test
pytest tests/test_new_account.py::test_amazon_account_creation_happy_flow_tc_001 -v --alluredir=allure-results

# Run with markers
pytest -m "allure_epic_amazon_account_management" --alluredir=allure-results -v
```

## Allure Reporting Features

### **Comprehensive Test Reports**
- **Epic/Feature/Story organization** for better test categorization
- **Step-by-step execution details** with screenshots
- **Test parameters** (emails, passwords, names, security codes)
- **Execution timeline** and duration

### **Rich Attachments**
- **Screenshots** at each test step and on completion
- **Page source** for debugging
- **Browser console logs** for error analysis
- **Test execution logs** for detailed traceability

### **Test Organization**
- **Epic:** Amazon Account Management
- **Feature:** Account Registration
- **Stories:** Happy Flow Registration, Negative Flow - Existing Email

## Test Reports

After test execution, you'll find:

###  **Allure Reports**
- **HTML Report:** `allure-report/index.html` (interactive)
- **Results Data:** `allure-results/` (raw data)
- **Attachments:** `allure-results/attachments/` (screenshots, logs)

###  **Traditional Reports**
- **HTML Report:** `reports/test_report.html`
- **Log File:** `test_execution.log`
- **Screenshots:** `screenshots/` (on test completion)

## Framework Architecture

### ExecutionBase (`execution_base.py`)
This file sets up the execution.
- **Base execution class** with setup and teardown methods
- **Automatic screenshot capture** on test completion
- **Logging configuration** with file and console output
- **Directory management** (screenshots, reports, allure-results)
- **Allure artifact integration** (screenshots, page source, browser logs)

### Page Object Model

#### BasePage (`pages/base_page.py`)
Common methods for all page objects like searching for elements , including error handling and waits.

#### HomePage (`pages/home_page.py`)
Amazon home page elements and actions for account creation


#### RegistrationPage (`pages/registration_page.py`)
Elements and actions relevant for registration pages.

### Flows (`flows/flows.py`)
Test flow orchestration and business logic implementation.

### Utilities

#### DriverManager (`utils/driver_manager.py`)
Chrome WebDriver management and configuration.


#### AllureUtils (`utils/allure_utils.py`)
Allure reporting utilities


#### FakeDataManager (`utils/fake_data_manager.py`)
Method for creating fake user information parameters.


## Troubleshooting and failure considerations

1. **Allure command not found:**
   ```bash
   # Verify installation
   allure --version
   
   # Reinstall if needed
   npm install -g allure-commandline
   ```

2. **WebDriver not found:**
   - The framework uses `webdriver-manager` to auto-download Chrome driver.
   - Ensure internet connection for driver download, or install manually.

3. **Element not found:**
   - Amazon may have update UI.
   - Slow internet connection.

