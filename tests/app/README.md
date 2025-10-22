# 🧪 Mobile App Automation Testing with Appium & Pytest
This project is a mobile automation framework built with:

🧰 Appium

🐍 Python + Pytest

☁️ Optional Sauce Labs support

📸 Screenshots on failure

🪵 Rich logging per test run

📊 HTML + Allure reports

### 📁 Project Structure

```
├── conftest.py                   # Global fixtures, logger, Sauce config
├── requirements.txt              # All dependencies
├── tests/
│   └── mobile_app/
│       ├── apps/                 # app and apk
│       ├── configs/              # Desired capabilites for iOS and Android
│       ├── drivers/              # Appium & Sauce Lab Drivers
│       ├── pages/                # Page objects
│       ├── tests/                # Test files
│       ├── utils/                # Helpers (e.g., assertions)
│       ├── pytest.ini            # configuration for pytest
│       ├── conftest.py           # Pytest fixture configuration for mobile_app
│       └── README.md             # Readme           
├── reports/
│   ├── logs/                     # Logs per run
│   └── screenshots/             # Screenshots on failure
```

`Note:` If this is first time running this project, follow iOS and Android setup instructions.
#### [🤖 Android Setup](./README_ANDROID.md)
#### [📱 iOS Setup](./README_IOS.md)

### ⚙️ Setup

#### 🔹 1. Install Python dependencies
```
pip install -r requirements.txt
```

#### 🔹 2. (Optional) Set environment variables for Sauce Labs
```
export SL_USERNAME=your-username
export SL_ACCESS_KEY=your-access-key
```

### ▶️ Running the Tests
✅ Run tests locally on Android:
```
pytest --platform android tests/mobile_app/tests
```

✅ Run tests on Sauce Labs:
```
pytest --sauce --platform android tests/mobile_app/tests
```


✅ Run tests locally on iOS:
```
pytest --sauce --platform ios tests/mobile_app/tests
```

✅ Run tests on Sauce Labs:
```
pytest --sauce --platform ios tests/mobile_app/tests
```

✅ Run a specific test:
```
pytest --platform android tests/mobile_app/tests/test_dashboard_loading.py
```

#### 🧾 Test Reports
Automatically created if pytest-html is installed. The report will be saved in the `reports` directory.
Find the report in `reports/test_report.html`.
Video & screenshots can be found in the `reports/videos` and `reports/screenshots` directories.
Video is only retained for the failed test cases on local environment.

#### 📝 HTML Report
```
open reports/test_report.html
```

#### 📊 Allure Report
✅ 2. Ensure You’re Generating Allure Results, and allure is installed on your system
```
allure generate reports/allure-results -o reports/allure-report --clean
```
Or if you want to open it directly:
```
allure serve reports/allure-results
```
