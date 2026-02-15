import os
from dotenv import load_dotenv

load_dotenv()

def get_env(name: str) -> str:
    value = os.getenv(name)
    if not value:
        raise RuntimeError(f"Missing required environment variable: {name}")
    return value

BROWSERSTACK_USERNAME = get_env("BROWSERSTACK_USERNAME")
BROWSERSTACK_ACCESS_KEY = get_env("BROWSERSTACK_ACCESS_KEY")
BROWSERSTACK_HUB_URL = "https://hub-cloud.browserstack.com/wd/hub"
RAPID_API_KEY = get_env("RAPID_API_KEY")
RAPID_API_HOST = get_env("RAPID_API_HOST")