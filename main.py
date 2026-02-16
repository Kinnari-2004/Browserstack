import argparse
from runners.local_runner import run_local
from runners.browserstack_runner import run_browserstack


def main():
    parser = argparse.ArgumentParser(description="Run automation locally or on BrowserStack")
    parser.add_argument(
        "--env",
        choices=["local", "browserstack"],
        required=True,
        help="Execution environment: local or browserstack"
    )

    args = parser.parse_args()

    if args.env == "local":
        print("\nRunning locally...")
        run_local()
    elif args.env == "browserstack":
        print("\nRunning on BrowserStack...")
        run_browserstack()


if __name__ == "__main__":
    main()
