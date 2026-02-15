import os
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.support.ui import WebDriverWait
from webdriver_manager.chrome import ChromeDriverManager

def create_local_driver():
    options = Options()
    options.add_argument("--headless=new")
    options.add_argument("--disable-gpu")
    options.add_argument("--no-sandbox")
    options.add_argument("--disable-dev-shm-usage")
    options.add_argument("--window-size=1920,1080")

    service = Service(ChromeDriverManager().install())

    driver = webdriver.Chrome(service=service, options=options)

    driver.set_page_load_timeout(40)
    driver.implicitly_wait(10)

    return driver

def create_browserstack_driver(caps: dict):
    username = os.getenv("BROWSERSTACK_USERNAME")
    access_key = os.getenv("BROWSERSTACK_ACCESS_KEY")

    if not username or not access_key:
        raise RuntimeError(
            "BrowserStack credentials missing. "
            "Set BROWSERSTACK_USERNAME and BROWSERSTACK_ACCESS_KEY."
        )

    remote_url = (
        f"https://{username}:{access_key}""@hub-cloud.browserstack.com/wd/hub"
    )

    options = Options()

    if "browserName" in caps:
        options.set_capability("browserName", caps["browserName"])
        options.set_capability(
            "browserVersion",
            caps.get("browserVersion", "latest")
        )

    bstack_options = {
        "projectName": "ElPais Scraper",
        "buildName": "Parallel Execution",
        "sessionName": caps.get("sessionName", "Session"),
        "seleniumVersion": "4.37.0",
        "networkLogs": False,
    }

    if "os" in caps:
        bstack_options["os"] = caps["os"]
        bstack_options["osVersion"] = caps["osVersion"]

    if "deviceName" in caps:
        bstack_options["deviceName"] = caps["deviceName"]
        bstack_options["realMobile"] = "true"
        bstack_options["osVersion"] = caps["osVersion"]

    options.set_capability("bstack:options", bstack_options)

    driver = webdriver.Remote(
        command_executor=remote_url,
        options=options
    )

    driver.set_page_load_timeout(60)
    driver.implicitly_wait(10)

    return driver

def safe_quit(driver):
    try:
        if driver:
            driver.quit()
    except Exception:
        pass