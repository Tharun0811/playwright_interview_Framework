from playwright.sync_api import sync_playwright
from pages.login_page import LoginPage
import pytest 
import os
from dotenv import load_dotenv
load_dotenv()

@pytest.fixture
def base_url():
    environment = os.getenv("ENV", "QA").upper()
    url = os.getenv(f"{environment}_URL")
    if not url:
        raise ValueError(f"Invlaid environment :{environment}")
    return url

@pytest.fixture(params=["chromium", "firefox", "webkit"],scope = "session")
def browser(request):
    with sync_playwright() as p :
        browser_type = getattr(p,request.param)
        browser = browser_type.launch(headless=False)
        yield browser
        browser.close()

@pytest.fixture
def browser_context(browser):
    context = browser.new_context()
    context.tracing.start(screenshots = True, snapshots = True, sources = True)
    yield context
    context.tracing.stop(path = "trace.zip")
    context.close()

@pytest.fixture
def page(browser_context, base_url):
    page = browser_context.new_page()
    page.goto(base_url)
    try:
        yield page 
    finally:
        page.close()

@pytest.fixture
def logged_in_user(page):
    login_page = LoginPage(page)
    login_page.login("standard_user", "secret_sauce")
    return page 
