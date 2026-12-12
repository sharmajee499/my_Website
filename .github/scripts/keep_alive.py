"""Open the Streamlit app in a headless browser so Community Cloud counts it as traffic.

If the app is asleep, click the "Yes, get this app back up!" button and wait for it to load.
Reads the app's address from the APP_URL environment variable.
"""
import os
import re
import sys

from playwright.sync_api import TimeoutError as PlaywrightTimeout
from playwright.sync_api import sync_playwright

WAKE_BUTTON = re.compile(r"get this app back up", re.IGNORECASE)


def main() -> int:
    url = os.environ.get("APP_URL", "").strip()
    if not url:
        print("APP_URL is not set. Add a STREAMLIT_APP_URL repository variable.", file=sys.stderr)
        return 1

    with sync_playwright() as p:
        browser = p.chromium.launch()
        page = browser.new_page()
        print(f"Opening {url}")
        page.goto(url, wait_until="domcontentloaded", timeout=60_000)

        wake = page.get_by_role("button", name=WAKE_BUTTON)
        try:
            wake.wait_for(timeout=15_000)
        except PlaywrightTimeout:
            print("The app is awake.")
        else:
            print("The app is asleep. Waking it up.")
            wake.click()
            try:
                wake.wait_for(state="detached", timeout=180_000)
            except PlaywrightTimeout:
                print("The app did not wake up within 3 minutes.", file=sys.stderr)
                browser.close()
                return 1
            print("The app is waking up.")

        # Stay on the page for a while so the visit registers as a real session.
        page.wait_for_timeout(30_000)
        browser.close()
    return 0


if __name__ == "__main__":
    sys.exit(main())
