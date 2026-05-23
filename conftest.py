"""
Pytest configuration and shared fixtures for Trade Me Search Functionality Tests
"""

import pytest
import time
import os
from datetime import datetime
from playwright.sync_api import sync_playwright, Page


def pytest_configure(config):
    """Configure pytest with custom settings."""
    config.addinivalue_line(
        "markers", 
        "functional: Mark test as functional test"
    )
    config.addinivalue_line(
        "markers",
        "performance: Mark test as performance test"
    )
    config.addinivalue_line(
        "markers",
        "accessibility: Mark test as accessibility test"
    )
    config.addinivalue_line(
        "markers",
        "compatibility: Mark test as compatibility test"
    )
    config.addinivalue_line(
        "markers",
        "api: Mark test as API test"
    )


@pytest.fixture(scope="session")
def browser():
    """
    Create and yield a Playwright browser instance (session-scoped).
    Browser is created once per test session and shared across all tests.
    """
    with sync_playwright() as p:
        browser = p.chromium.launch(
            headless=True,
            args=['--disable-blink-features=AutomationControlled']
        )
        yield browser
        browser.close()


@pytest.fixture
def page(browser):
    """
    Create a new page for each test (function-scoped).
    Each test gets a fresh page instance.
    """
    page = browser.new_page()
    page.set_default_timeout(30000)  # 30 second timeout
    page.goto("https://www.tmsandbox.co.nz/")
    yield page
    page.close()


@pytest.fixture
def search_page(page):
    """
    Provide page object with search elements already located.
    """
    from test_search_functionality import SearchPage
    return SearchPage(page)


@pytest.fixture
def test_data():
    """Provide common test data."""
    return {
        "valid_keywords": ["phone", "laptop", "car", "house"],
        "special_chars": ["!@#$%", "<script>", "';--", "../../"],
        "unicode_text": ["🔍 emoji", "中文测试", "العربية", "Ελληνικά"],
    }


@pytest.fixture
def performance_baseline():
    """Define performance baseline expectations."""
    return {
        "page_load_timeout": 3.0,      # seconds
        "search_response_timeout": 2.0,  # seconds
        "typing_max_time": 5.0,         # seconds
    }


# ==================== HOOKS ====================

def pytest_runtest_setup(item):
    """Run before each test."""
    print(f"\n{'='*60}")
    print(f"Starting test: {item.name}")
    print(f"Time: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    print(f"{'='*60}")


def pytest_runtest_teardown(item):
    """Run after each test."""
    print(f"Test completed: {item.name}")


@pytest.hookimpl(tryfirst=True, hookwrapper=True)
def pytest_runtest_makereport(item, call):
    """Create test report with additional info."""
    outcome = yield
    rep = outcome.get_result()
    
    if rep.when == "call":
        if rep.failed:
            print(f"\n❌ FAILED: {item.name}")
        elif rep.passed:
            print(f"\n✅ PASSED: {item.name}")
        else:
            print(f"\n⚠️  SKIPPED: {item.name}")


# ==================== UTILITY FIXTURES ====================

@pytest.fixture
def wait_helper():
    """Provide helper methods for waiting."""
    class WaitHelper:
        @staticmethod
        def wait_for_condition(condition_func, timeout=5, interval=0.1):
            """Wait for a condition to be true."""
            start = time.time()
            while time.time() - start < timeout:
                if condition_func():
                    return True
                time.sleep(interval)
            return False
        
        @staticmethod
        def measure_time(func, *args, **kwargs):
            """Measure execution time of a function."""
            start = time.time()
            result = func(*args, **kwargs)
            elapsed = time.time() - start
            return result, elapsed
    
    return WaitHelper()


@pytest.fixture
def screenshot_on_failure(page, request):
    """Take screenshot on test failure."""
    yield
    
    if request.node.rep_call.failed:
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        filename = f"screenshots/failure_{request.node.name}_{timestamp}.png"
        
        # Create screenshots directory if it doesn't exist
        os.makedirs("screenshots", exist_ok=True)
        
        try:
            page.screenshot(path=filename)
            print(f"\n📸 Screenshot saved: {filename}")
        except Exception as e:
            print(f"Failed to capture screenshot: {e}")


# ==================== BROWSER CONFIGURATION ====================

def pytest_addoption(parser):
    """Add custom command line options."""
    parser.addoption(
        "--headed",
        action="store_true",
        default=False,
        help="Run tests in headed mode (see browser window)"
    )
    parser.addoption(
        "--browser",
        action="store",
        default="chromium",
        help="Specify browser: chromium, firefox, webkit"
    )


@pytest.fixture
def headed_mode(request):
    """Check if headed mode is enabled."""
    return request.config.getoption("--headed")


@pytest.fixture
def browser_type_name(request):
    """Get browser type from command line option."""
    return request.config.getoption("--browser")
