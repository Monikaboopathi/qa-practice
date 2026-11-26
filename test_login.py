from playwright.sync_api import sync_playwright

URL = "https://monikaboopathi.github.io/qa-practice/"


def login(page, user, password):
    page.goto(URL)
    page.fill("#username", user)
    page.fill("#password", password)
    page.click("#login-button")


def test_valid_login():
    with sync_playwright() as p:
        browser = p.chromium.launch()
        page = browser.new_page()
        login(page, "admin", "1234")
        assert "Welcome, admin" in page.inner_text("#welcome-text")
        browser.close()


def test_invalid_login():
    with sync_playwright() as p:
        browser = p.chromium.launch()
        page = browser.new_page()
        login(page, "admin", "wrong")
        assert "Invalid username or password" in page.inner_text("#message")
        browser.close()


def test_empty_fields():
    with sync_playwright() as p:
        browser = p.chromium.launch()
        page = browser.new_page()
        login(page, "", "")
        assert "Enter both username and password" in page.inner_text("#message")
        browser.close()


def test_account_lock():
    with sync_playwright() as p:
        browser = p.chromium.launch()
        page = browser.new_page()
        page.goto(URL)
        for _ in range(3):
            page.fill("#username", "admin")
            page.fill("#password", "wrong")
            page.click("#login-button")
        assert "Account locked" in page.inner_text("#message")
        browser.close()