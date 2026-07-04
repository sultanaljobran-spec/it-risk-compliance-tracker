from pathlib import Path

from playwright.sync_api import sync_playwright


BASE_URL = "http://127.0.0.1:5000"
OUTPUT_DIR = Path(__file__).resolve().parents[1] / "docs" / "screenshots"


def login(page, email, password):
    page.goto(f"{BASE_URL}/login", wait_until="networkidle")
    page.fill("input[name='email']", email)
    page.fill("input[name='password']", password)
    page.click("button")
    page.wait_for_load_state("networkidle")


def logout(page):
    page.goto(f"{BASE_URL}/logout", wait_until="networkidle")


def capture(page, filename, path):
    page.goto(f"{BASE_URL}{path}", wait_until="networkidle")
    page.wait_for_timeout(500)
    page.screenshot(path=str(OUTPUT_DIR / filename), full_page=False)


def main():
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    with sync_playwright() as p:
        browser = p.chromium.launch()
        context = browser.new_context(viewport={"width": 1920, "height": 1080}, device_scale_factor=1)
        page = context.new_page()

        page.goto(f"{BASE_URL}/login", wait_until="networkidle")
        page.screenshot(path=str(OUTPUT_DIR / "01-login-page.png"), full_page=False)

        login(page, "admin@example.com", "admin123")
        capture(page, "02-admin-dashboard.png", "/dashboard/")
        capture(page, "03-risk-register.png", "/risks/")
        capture(page, "04-risk-details.png", "/risks/1")
        capture(page, "05-assets-register.png", "/assets/")
        capture(page, "06-controls-library.png", "/controls/")
        capture(page, "07-mitigation-plans.png", "/mitigations/")
        capture(page, "08-compliance-checklist.png", "/compliance/")
        capture(page, "09-evidence-records.png", "/evidence/")
        capture(page, "10-reports.png", "/reports/")
        capture(page, "11-audit-logs.png", "/reports/audit-logs")

        logout(page)
        login(page, "manager@example.com", "manager123")
        capture(page, "12-manager-dashboard.png", "/dashboard/")
        capture(page, "15-access-denied.png", "/audit-logs/")

        logout(page)
        login(page, "analyst@example.com", "analyst123")
        capture(page, "13-risk-analyst-dashboard.png", "/dashboard/")

        logout(page)
        login(page, "owner@example.com", "owner123")
        capture(page, "14-control-owner-dashboard.png", "/dashboard/")

        browser.close()


if __name__ == "__main__":
    main()
