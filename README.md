# Automation Test

## Document Structure
```
automation-test/
├── src/                                    # Source code for the application
│   ├── user.py                             # Handles user-related logic (e.g., authentication, profiles)
│   ├── order.py                            # Manages order-related functionality (e.g., creation, updates)
│   └── api/                                # API-related source code (e.g., endpoints, services)
├── tests/                                  # Test code for the project
│   ├── common/                             # Shared modules or utilities for tests
│   ├── unit/                               # Unit tests for individual components
│   │   ├── test_user.py                    # Unit tests for user-related functionality
│   │   └── test_order.py                   # Unit tests for order-related functionality
│   ├── api/                                # API tests for endpoints and services
│   │   └── test_api.py                     # Test cases for API functionality
│   ├── web/                                # Web UI tests using automation tools (e.g., Selenium)
│   │   ├── pages/                          # Page Object models for web pages
│   │   │   ├── login_page.py               # Page Object for login page
│   │   │   └── dashboard_page.py           # Page Object for dashboard page
│   │   └── test_web.py                     # Test cases for web UI functionality
│   ├── mobile_app/                         # Mobile app tests using automation tools (Appium)
│   │   ├── apps/                           # Page Object models for mobile app screens
│   │   │   ├── ios_app.app                 # Place iOS simulator build here
│   │   │   └── android.apk                 # place Android emulator build here
│   │   ├── configs/                        # Desired capabilities for Appium
│   │   │   ├── android_caps.json           # Android capabilities
│   │   │   └── ios_caps.json               # iOS capabilities
│   │   ├── driver/                         # Desired capabilities for Appium
│   │   │   ├── driver_factory.py           # Driver loader for Appium
│   │   │   ├── sauce_lab_driver.py         # SauceLab Driver
│   │   ├── pages/                          # Page Object models for mobile app screens
│   │   │   ├── login_screen.py             # Page Object for mobile login screen
│   │   │   └── payment_screen.py           # Page Object for mobile payment screen
│   │   ├── utils/                          # Page Object models for mobile app screens
│   │   │   ├── locators.py                 # Locators for mobile app screens
│   │   │   └── look_up.py                  # Look up for mobile app screens
│   │   │   └── timers.py                   # Time out for mobile app screens
│   │   ├── tests/                          # Page Object models for mobile app screens
│   │   │   └── test_dashboard_loading.py   # mobile test cases
│   │   └── pytest.ini                      # Configuration file for Pytest settings
│   │   └── conftest.py                     # Pytest fixture configuration for mobile_app
│   ├── integration/                        # Integration tests for system-wide functionality
│   │   └── test_db.py                      # Tests for database interactions
│   ├── data/                               # Test data files for various test cases
│   │   └── users.json                      # JSON file containing user data for tests
│   └── conftest.py                         # Global Pytest fixture configuration
├── reports/                                # Directory for test reports and outputs
│   ├── allure-results/                     # Allure test report results
│   ├── htmlcov/                            # Code coverage reports in HTML format
│   └── screenshots/                        # Screenshots for failed web and app tests
├── requirements.txt                        # Project dependencies for Python packages
├── pytest.ini                              # Configuration file for Pytest settings
└── .gitignore                              # Git ignore file for excluding files from version control
```
## How to run test cases locally
### clone codes
```
git clone https://gitlab.gettr.fyi/alex1/automation-test.git
```
### Install Pyhon and create a virtual env
```
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
pip install -r requirements.txt
```
### run pytest
`Note:` This will run all the test cases excluding the mobile app tests
```commandline
pytest
```

### Run mobile app tests
To run the mobile app test cases refer to [Mobile App Automation Testing with Appium & Pytest](./tests/mobile_app/README.md)

#### Quick Commands for Mobile Testing

**Local Testing:**
```bash
# Run all Android tests locally
pytest --platform android tests/mobile_app/tests

# Run specific home page explore test locally
pytest --platform android tests/mobile_app/tests/smoke_tests/home_page/test_explore_tab_post_interactions_and_scrolling.py -v -s 
```

**BrowserStack Cloud Testing:**
```bash
# Run Android home page explore test on BrowserStack
pytest --platform android --env browserstack tests/mobile_app/tests/smoke_tests/home_page/test_explore_tab_post_interactions_and_scrolling.py -v -s
 
```

**Prerequisites for BrowserStack:**
- Set environment variables: `BROWSERSTACK_USERNAME`, `BROWSERSTACK_ACCESS_KEY`
- Set authentication variables: `USERNAME`, `PASSWORD`
## Generate Test Reports

## CI/CD Pipeline

Automated GitLab pipeline that runs mobile app tests on BrowserStack and sends reports to Slack.

### How to Trigger

**Manual Trigger (Recommended):**
1. Navigate to GitLab project → **Build > Pipelines**
2. Click **Run Pipeline** → Select branch → **Run Pipeline**

**Individual Jobs:**
- Run specific platform tests by clicking the play button on `run_android_tests` or `run_ios_tests`
- Generate reports manually via `generate_allure_report` job
- Send Slack notifications via `send_test_report` job

### Prerequisites

**Required GitLab CI/CD Variables:**
- `BROWSERSTACK_USERNAME` & `BROWSERSTACK_ACCESS_KEY`
- `SLACK_WEBHOOK_URL`

**Test Configuration:**
- Test cases must be tagged with `stage_1` marker
- BrowserStack capabilities: `tests/mobile_app/configs/browserstack_*_caps.json`

### Pipeline Stages

1. **Test**: Executes `stage_1` tests on Android/iOS via BrowserStack
2. **Report**: Generates Allure reports from test results
3. **Notify**: Sends comprehensive report to configured Slack channel

### Results & Troubleshooting

**View Results:**
- GitLab artifacts (Allure reports)
- Slack channel notifications
- BrowserStack dashboard (execution videos/logs)

**Common Issues:**
- Verify BrowserStack credentials and quota
- Check Slack webhook configuration
- Ensure test cases have `stage_1` marker
- Review job logs in **Build > Pipelines**