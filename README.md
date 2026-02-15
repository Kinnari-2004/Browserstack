# Selenium Automation – BrowserStack Technical Assignment

A professional web scraping automation project that extracts articles from El País Opinion section, translates titles to English, analyzes word frequency, and executes tests across multiple browsers and devices using BrowserStack.

---

## ✅ Assignment Coverage

- ✅ Visit El País Opinion section (Spanish website)
- ✅ Scrape first 5 articles from the Opinion section
- ✅ Print article titles and content in Spanish
- ✅ Download cover images to local machine (if available)
- ✅ Translate article titles to English using RapidAPI Translation API
- ✅ Identify words repeated more than twice across all translated titles
- ✅ Run locally to verify functionality
- ✅ Execute on BrowserStack across 5 parallel threads (desktop + mobile)

---

## 📂 Project Structure

```
Browserstack/
│
├── core/
│   ├── scraper.py          # Article scraping logic
│   ├── translator.py       # Translation API integration
│   ├── analyzer.py         # Word frequency analysis
│   └── driver_factory.py   # WebDriver creation (local + BrowserStack)
│
├── runners/
│   ├── local_runner.py     # Local Chrome execution
│   └── browserstack_runner.py  # BrowserStack parallel execution
│
├── main.py                 # Main entry point (runs both local + BrowserStack)
├── config.py               # Configuration management
├── .env                    # Environment variables (credentials)
├── requirements.txt        # Python dependencies
```

Images are saved in the `images/` folder during local execution. BrowserStack tests run without downloading images for optimal performance.

---

## 🚀 Quick Start

### Prerequisites
- Python 3.10+
- BrowserStack account ([Sign up for free trial](https://www.browserstack.com/users/sign_up))
- RapidAPI account ([Get free API key](https://rapidapi.com/googlecloud/api/google-translate1))

### Installation

1. **Clone the repository**
```bash
git clone https://github.com/Kinnari-2004/Browserstack.git
cd Browserstack
```

2. **Install dependencies**
```bash
pip install -r requirements.txt
```

3. **Configure credentials**

Create a `.env` file in the root directory:
```bash
BROWSERSTACK_USERNAME=your_browserstack_username
BROWSERSTACK_ACCESS_KEY=your_browserstack_access_key
RAPID_API_KEY=your_rapidapi_key
RAPID_API_HOST=google-translate113.p.rapidapi.com
```

---

## ▶️ Run the Project
Install all dependencies:
```bash
pip install -r requirements.txt
```

### Run Both Local + BrowserStack (Recommended)
```bash
python main.py
```

This will:
1. Execute locally on Chrome (with image downloads)
2. Execute on BrowserStack across 5 parallel sessions

## 🌐 BrowserStack Configuration

Tests execute in parallel across **5 different platforms**:

| Platform | OS | Browser | Device |
|----------|----|---------| -------|
| Desktop | Windows 11 | Chrome | Latest |
| Desktop | Windows 10 | Edge | Latest |
| Desktop | macOS Big Sur | Chrome | Latest |
| Mobile | Android 12 | Chrome | Samsung Galaxy S22 Ultra |
| Mobile | iOS 15 | Safari | iPhone 13 |

Configuration can be modified in `browserstack.yml`.

---

## 📊 Sample Output

### Local Execution
```
======================================================================
LOCAL EXECUTION
======================================================================

Article 1/5
Title:   Una Alianza nueva, entre iguales
Content: Europa debe estar a la altura de un nuevo paradigma...
Image:   ✅ Saved

======================================================================
TRANSLATED TITLES
======================================================================
A new Alliance, between equals
The political hand in culture
Dawn after the long night
The land of last things
Thermodynamics of a kiss

======================================================================
WORD ANALYSIS
======================================================================
Words repeated more than twice:
the : 4
```

### BrowserStack Execution
```
======================================================================
BROWSERSTACK: 5 Parallel Sessions
======================================================================

Starting: Win11-Chrome
Starting: Win10-Edge
Starting: Mac-Chrome
Starting: Android-S22
Starting: iOS-iPhone13

Completed: Win11-Chrome
Completed: Mac-Chrome
Completed: Win10-Edge
Completed: Android-S22
Completed: iOS-iPhone13

======================================================================
Summary: 5 passed, 0 failed out of 5 sessions
======================================================================
```

## 🔍 View Test Results

### BrowserStack Dashboard
View detailed test execution, screenshots, and logs:

**Public Build URL:**
https://automate.browserstack.com/projects/ElPais+Scraper/builds/Parallel+Execution/2?tab=sessions&public_token=01c58a69898d492aeae9573e73d02e2e046e8acd99f0c76559d4fa972626502c

---

## 🛠️ Technical Implementation

### Key Features
- **Modular Architecture:** Separation of concerns (scraping, translation, analysis)
- **Thread-Safe Execution:** Lock mechanisms for parallel BrowserStack runs
- **Error Handling:** Retry logic for stale elements and API failures
- **Cross-Browser Testing:** Desktop + Mobile coverage
- **Session Status Tracking:** Automatic pass/fail marking in BrowserStack
- **Environment-Based Config:** Secure credential management via `.env`

### Technologies Used
- **Selenium WebDriver** - Browser automation
- **BrowserStack Cloud Grid** - Cross-browser testing infrastructure
- **RapidAPI Google Translate** - Translation service
- **Python Threading** - Parallel execution
- **dotenv** - Environment variable management

---

## 📦 Dependencies

See `requirements.txt`:
```
selenium>=4.0.0
webdriver-manager>=4.0.0
requests>=2.28.0
python-dotenv>=1.0.0
```



## 📈 Performance Metrics

- **Local Execution:** ~30-45 seconds (5 articles + images)
- **BrowserStack Parallel:** ~60-90 seconds (5 sessions × 5 articles)
- **Translation:** ~2-3 seconds (5 API calls)

This implementation demonstrates end-to-end Selenium automation with API integration, parallel execution, and BrowserStack cloud testing.
- **Total Execution Time:** ~90-120 seconds (both modes)

