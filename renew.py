import os
from playwright.sync_api import sync_playwright

EMAIL = os.environ.get("ZAMPTO_EMAIL")
PASSWORD = os.environ.get("ZAMPTO_PASSWORD")

def run():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        page = browser.new_page()

        # 1. Go to Zampto login page
        page.goto("https://zampto.net")
        page.wait_for_timeout(5000)

        # 2. Log in using your GitHub Secrets
        page.fill('input[type="email"], input[name="email"]', EMAIL)
        page.fill('input[type="password"], input[name="password"]', PASSWORD)
        page.get_by_role("button", name="Login", exact=True).click()

        # 3. Go to your exact server console page
        page.wait_for_timeout(5000)
        page.goto("https://zampto.netserver-console?id=20216")
        page.wait_for_load_state("networkidle")

        # 4. Click the specific Renewal button
        page.get_by_role("button", name="Renew", exact=True).click()

        # Wait 5 seconds to make sure the request finishes
        page.wait_for_timeout(5000)
        print("Renewal attempt completed!")
        browser.close()

if __name__ == "__main__":
    run()
