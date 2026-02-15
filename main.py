from runners.local_runner import run_local
from runners.browserstack_runner import run_browserstack

if __name__ == "__main__":
    print("Running locally...")
    run_local()

    print("\nRunning on BrowserStack...")
    run_browserstack()