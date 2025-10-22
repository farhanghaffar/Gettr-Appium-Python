# 🌐 Web Automation Testing with Selenium + Pytest

This framework provides a **scalable, maintainable, and robust solution** for **web automation** using **Selenium** and **Pytest**.  
It supports **parallel execution, rich reporting, screenshots on failure, CI/CD integration, and optional Sauce Labs support**.

---

## ✨ Features
- 🕸️ **Selenium** for browser automation (Chrome, Firefox, Edge, etc.).
- 🐍 **Pytest** for structured, scalable test execution.
- ⚡ **Parallel execution** with `pytest-xdist`.
- 📸 **Automatic screenshots & logs** on test failure.
- 📊 **Reports**: Allure & HTML (pytest-html).
- 🧩 **Page Object Model (POM)** for maintainability.
---

## 🗂 Project Structure
```
├── conftest.py # Global fixtures, logger, Sauce config
├── requirements.txt # All dependencies
├── tests/
│ └── web/
│   ├── page_objects/ # Page Object Models
│   ├── test_data/ # data files for tests
│   ├── tests/ # Test files
│   ├── utils/ # Helpers (e.g., assertions, waits, logger)
│   ├── conftest.py # Pytest fixture configuration for web
│   ├── pytest.ini # Pytest configuration for web
│   └── README.md # Documentation (this file)
├── reports/
│ ├── logs/ # Logs per run
│ └── screenshots/ # Screenshots on failure
│ └── videos/ # Videos on failure
```
## 🚀 Getting Started

### 1️⃣ Install Dependencies
```bash
pip install -r requirements.txt
```

#### Install browser drivers
Selenium requires a browser driver (e.g., ChromeDriver, GeckoDriver). The framework can use `webdriver-manager` for automatic driver management, or you can manually download drivers.

To use `webdriver-manager` (recommended):
```bash
pip install webdriver-manager
```

## 2️⃣ Environment Setup

### 2.1 Update your .env before running tests
Copy `example.env` to `.env` and update the values as needed for your environment:

#### Example .env file:
```
BASE_URL=https://your-app-url.com
USERNAME=your-username
PASSWORD=your-password
CHROMEDRIVER_VERSION=114.0.5735.90
```

### 2.2 How to find the correct CHROMEDRIVER_VERSION
To ensure compatibility, your `CHROMEDRIVER_VERSION` should match your installed Chrome browser version. Here’s how to find it:

1. **Find your Chrome version:**
  - Open Chrome and go to `chrome://settings/help` or click the three dots > Help > About Google Chrome.
  - Note the full version number (e.g., `114.0.5735.90`).
2. **Find the matching ChromeDriver version:**
  - Go to the [ChromeDriver downloads page](https://sites.google.com/chromium.org/driver/).
  - Find the ChromeDriver version that matches your Chrome major version (e.g., for Chrome 114.x, use ChromeDriver 114.x).
  - Copy the full version string (e.g., `114.0.5735.90`).
3. **Update your `.env` file:**
  - Set `CHROMEDRIVER_VERSION` in your `.env` to the version you found:
    ```
    CHROMEDRIVER_VERSION=114.0.5735.90
    ```
The framework will automatically load variables from `.env` before running tests.


### 2️⃣ Run Tests

Run all web tests (video recording enabled by default):
```bash
pytest tests/web
```


#### Video Recording (Web)
Video recording is controlled by the `--record-video` flag:

- `--record-video=none` (default): No video is recorded.
- `--record-video=failed`: Record and attach video only for failed tests.
- `--record-video=all`: Record and attach video for all tests (pass and fail).

Examples:
```bash
# Record video only for failed tests
pytest tests/web --record-video=failed

# Record video for all tests
pytest tests/web --record-video=all

# Disable video recording (default)
pytest tests/web --record-video=none
```
Videos are saved in `reports/web/videos/`.
Requires [ffmpeg](https://ffmpeg.org/download.html) to be installed and available in your system PATH.

#### Install ffmpeg (Windows, using scoop)
If you are on Windows and use [scoop](https://scoop.sh/), you can install ffmpeg with:
```bash
scoop install ffmpeg
```

### 5️⃣ Install Allure CLI (for Allure reports)
Allure reports require the Allure command-line tool. Install it from:
- [Allure installation guide](https://docs.qameta.io/allure/#_installing_a_commandline)
- For Windows (scoop):
  ```bash
  scoop install allure
  ```
- For Mac (brew):
  ```bash
  brew install allure
  ```
- Or download from https://github.com/allure-framework/allure2/releases