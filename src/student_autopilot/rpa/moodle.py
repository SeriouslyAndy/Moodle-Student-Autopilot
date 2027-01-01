"""Log in to Moodle and collect assignments. Read-only: never submits anything."""

from playwright.sync_api import Page, sync_playwright

from .. import config


def login(page: Page, base_url: str, username: str, password: str) -> None:
    """Log in through Moodle's standard form.

    TODO: if the university uses single sign-on, replace this with its flow.
    """
    page.goto(f"{base_url}/login/index.php")
    page.fill("#username", username)
    page.fill("#password", password)
    page.click("#loginbtn")
    page.wait_for_load_state()
    if "/login/" in page.url:
        raise RuntimeError("Moodle login failed. Check the username and password.")


def collect_assignments(page: Page, base_url: str) -> list[dict]:
    """Return raw records in the format described in docs/architecture.md.

    TODO: open f"{base_url}/calendar/view.php?view=upcoming" and read each event.
    The selectors depend on the Moodle version and theme, so check the real page.
    """
    raise NotImplementedError("Moodle scraping is not written yet")


def scrape() -> list[dict]:
    base_url = config.require("MOODLE_URL").rstrip("/")
    username = config.require("MOODLE_USERNAME")
    password = config.require("MOODLE_PASSWORD")

    with sync_playwright() as p:
        browser = p.chromium.launch(headless=config.headless())
        try:
            page = browser.new_page()
            login(page, base_url, username, password)
            return collect_assignments(page, base_url)
        finally:
            browser.close()
