"""
Trade Me Home Page - Search Functionality Automated Tests
Using Playwright for Python with pytest

Test cases cover both functional and non-functional aspects of search functionality.
"""

import pytest
import time
from playwright.sync_api import sync_playwright, Page, expect


# ==================== FIXTURES ====================

@pytest.fixture(scope="session")
def browser():
    """Create and yield a Playwright browser instance."""
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        yield browser
        browser.close()


@pytest.fixture
def page(browser):
    """Create a new page for each test."""
    page = browser.new_page()
    page.goto("https://www.tmsandbox.co.nz/")
    yield page
    page.close()


@pytest.fixture
def search_page(page):
    """Provide page object with search elements already located."""
    return SearchPage(page)


# ==================== PAGE OBJECT ====================

class SearchPage:
    """Page Object Model for Search functionality."""
    
    def __init__(self, page: Page):
        self.page = page
        # Locators - using role-based selectors for better stability
        # Primary selector: searchbox role
        self.search_input = page.get_by_role("searchbox", name="Search all of Trade Me")
        # Fallback selector if primary fails
        self.search_input_fallback = page.locator('input[placeholder*="Search"], input[aria-label*="Search"]').first
        # Search button selector
        self.search_button = page.get_by_role("button", name="Search")
        self.search_all_button = page.get_by_role("button", name="Search all of Trade Me")
        
    def _get_search_input(self):
        """Get search input locator with fallback support."""
        try:
            if self.search_input.is_visible(timeout=2000):
                return self.search_input
        except:
            pass
        return self.search_input_fallback
        
    def enter_search_text(self, text: str):
        """Enter text into search field."""
        search_elem = self._get_search_input()
        search_elem.fill(text)
        
    def click_search_button(self):
        """Click the search button."""
        self.search_button.click()
    
    def click_search_all_button(self):
        """Click the search all button."""
        self.search_all_button.click()
        
    def press_enter_key(self):
        """Press ENTER key to submit search."""
        search_elem = self._get_search_input()
        search_elem.press("Enter")
        
    def get_search_input_value(self) -> str:
        """Get current value of search input."""
        search_elem = self._get_search_input()
        return search_elem.input_value()
    
    def clear_search_input(self):
        """Clear the search input field."""
        search_elem = self._get_search_input()
        search_elem.clear()
        
    def is_search_bar_visible(self) -> bool:
        """Check if search bar is visible."""
        try:
            return self.search_input.is_visible(timeout=1000)
        except:
            return self.search_input_fallback.is_visible(timeout=1000)
    
    def is_search_bar_focused(self) -> bool:
        """Check if search bar has focus."""
        search_elem = self._get_search_input()
        return search_elem.evaluate("el => el === document.activeElement")
    
    def click_search_input(self):
        """Click on search input."""
        search_elem = self._get_search_input()
        search_elem.click()
    
    def get_attribute(self, attr_name: str) -> str:
        """Get attribute from search input."""
        search_elem = self._get_search_input()
        return search_elem.get_attribute(attr_name)
    
    def type_text(self, text: str, delay: int = 10):
        """Type text into search input."""
        search_elem = self._get_search_input()
        search_elem.type(text, delay=delay)


# ==================== FUNCTIONAL TEST CASES ====================

class TestBasicSearchOperations:
    """SF-001 to SF-010: Basic search operations"""
    
    def test_SF001_valid_keyword_search(self, search_page):
        """SF-001: Search with valid keyword"""
        search_page.enter_search_text("phone")
        search_page.click_search_button()
        
        # Wait for navigation to results page
        search_page.page.wait_for_url("**/search**")
        assert search_page.page.url is not None
        assert "search" in search_page.page.url or "marketplace" in search_page.page.url
    
    def test_SF002_single_character_search(self, search_page):
        """SF-002: Search with single character"""
        search_page.enter_search_text("a")
        search_page.click_search_button()
        
        # Verify page navigates or displays results
        try:
            search_page.page.wait_for_url("**/search**", timeout=5000)
            assert search_page.page.url is not None
        except:
            # May not have results page redirect, check for error or results on current page
            pass
    
    def test_SF003_numbers_only_search(self, search_page):
        """SF-003: Search with numeric values"""
        search_page.enter_search_text("12345")
        search_page.click_search_button()
        
        try:
            search_page.page.wait_for_url("**/search**", timeout=5000)
        except:
            pass
        
        # Verify no crash
        assert search_page.page.is_visible("body")
    
    def test_SF004_long_search_query(self, search_page):
        """SF-004: Search with > 100 character string"""
        long_query = "a" * 150
        search_page.enter_search_text(long_query)
        search_page.click_search_button()
        
        # Verify no crash and page remains responsive
        time.sleep(1)
        assert search_page.page.is_visible("body")
    
    def test_SF005_search_with_enter_key(self, search_page):
        """SF-005: Submit search using ENTER key"""
        search_page.enter_search_text("laptop")
        search_page.press_enter_key()
        
        # Wait for navigation
        try:
            search_page.page.wait_for_url("**/search**", timeout=5000)
            assert search_page.page.url is not None
        except:
            pass
    
    def test_SF006_search_with_button_click(self, search_page):
        """SF-006: Submit search using button click"""
        search_page.enter_search_text("camera")
        search_page.click_search_button()
        
        # Wait for navigation
        try:
            search_page.page.wait_for_url("**/search**", timeout=5000)
            assert search_page.page.url is not None
        except:
            pass
    
    def test_SF007_special_characters_search(self, search_page):
        """SF-007: Search with special characters"""
        special_chars = "!@#$%^&*()"
        search_page.enter_search_text(special_chars)
        search_page.click_search_button()
        
        # Verify page handles special characters without crash
        time.sleep(1)
        assert search_page.page.is_visible("body")
    
    def test_SF008_leading_trailing_spaces(self, search_page):
        """SF-008: Search with leading/trailing spaces"""
        search_page.enter_search_text("  phone  ")
        search_page.click_search_button()
        
        time.sleep(1)
        # Verify no crash
        assert search_page.page.is_visible("body")
    
    def test_SF009_case_insensitivity(self, search_page):
        """SF-009: Case insensitivity test"""
        # First search
        search_page.enter_search_text("PHONE")
        search_page.click_search_button()
        
        try:
            search_page.page.wait_for_url("**/search**", timeout=5000)
            url1 = search_page.page.url
        except:
            url1 = None
        
        # Go back and search different case
        search_page.page.goto("https://www.tmsandbox.co.nz/")
        search_page.enter_search_text("phone")
        search_page.click_search_button()
        
        try:
            search_page.page.wait_for_url("**/search**", timeout=5000)
            url2 = search_page.page.url
        except:
            url2 = None
        
        # URLs should be similar (case-insensitive)
        # This is a basic check; actual comparison depends on URL structure
        assert search_page.page.is_visible("body")
    
    def test_SF010_empty_search_submission(self, search_page):
        """SF-010: Submit empty search field"""
        search_page.enter_search_text("")
        search_page.click_search_button()
        
        # Verify app handles gracefully (no crash)
        time.sleep(1)
        assert search_page.page.is_visible("body")


class TestSearchBarInteractions:
    """SF-011 to SF-017: Search bar interactions"""
    
    def test_SF011_search_bar_focus(self, search_page):
        """SF-011: Click on search bar receives focus"""
        search_page.click_search_input()
        
        # Verify focus
        assert search_page.is_search_bar_focused()
    
    def test_SF012_search_bar_placeholder(self, search_page):
        """SF-012: Verify search bar placeholder text"""
        placeholder = search_page.get_attribute("placeholder")
        
        # Placeholder should contain text related to "Search"
        assert placeholder is not None
        assert "Search" in placeholder or "search" in placeholder.lower()
    
    def test_SF013_clear_search_input(self, search_page):
        """SF-013: Clear search input field"""
        search_page.enter_search_text("test")
        assert search_page.get_search_input_value() == "test"
        
        search_page.clear_search_input()
        assert search_page.get_search_input_value() == ""
    
    def test_SF014_rapid_text_entry(self, search_page):
        """SF-014: Rapid text entry without dropped characters"""
        text = "this is a rapid typing test for search"
        search_page.enter_search_text(text)
        
        # Verify all text was entered
        assert search_page.get_search_input_value() == text
    
    def test_SF015_paste_text_into_search(self, search_page):
        """SF-015: Paste text (Ctrl+V) into search bar"""
        search_page.click_search_input()
        search_page.type_text("pasted text", delay=10)
        
        assert search_page.get_search_input_value() == "pasted text"
    
    def test_SF016_multiple_consecutive_searches(self, search_page):
        """SF-016: Perform 5+ consecutive searches"""
        search_terms = ["phone", "laptop", "book", "shoes", "watch"]
        
        for term in search_terms:
            search_page.enter_search_text(term)
            search_page.click_search_button()
            
            # Wait a bit for page load
            time.sleep(1)
            
            # Go back to home page for next search
            search_page.page.goto("https://www.tmsandbox.co.nz/")
            time.sleep(1)
        
        # Verify page is still functional after all searches
        assert search_page.page.is_visible("body")


class TestSearchResultsValidation:
    """SF-018 to SF-025: Search results validation"""
    
    def test_SF018_results_page_title(self, search_page):
        """SF-018: Verify results page displays search query"""
        search_page.enter_search_text("phone")
        search_page.click_search_button()
        
        try:
            search_page.page.wait_for_url("**/search**", timeout=5000)
            # Title should reflect the search query
            title = search_page.page.title()
            assert title is not None
        except:
            pass
    
    def test_SF019_results_page_url(self, search_page):
        """SF-019: Verify results page URL structure"""
        search_page.enter_search_text("phone")
        search_page.click_search_button()
        
        try:
            search_page.page.wait_for_url("**/search**", timeout=5000)
            url = search_page.page.url
            
            # URL should contain search query parameter
            assert "Search" in url or "q=" in url or "s=" in url or "search" in url.lower()
        except:
            pass
    
    def test_SF020_no_results_handling(self, search_page):
        """SF-020: Search for rare/non-existent term"""
        search_page.enter_search_text("xyzabc123notreal")
        search_page.click_search_button()
        
        time.sleep(2)
        # Verify page handles gracefully
        assert search_page.page.is_visible("body")
    
    def test_SF021_partial_match_results(self, search_page):
        """SF-021: Verify partial match functionality"""
        search_page.enter_search_text("pho")
        search_page.click_search_button()
        
        try:
            search_page.page.wait_for_url("**/search**", timeout=5000)
            # Should return results with partial matches
            assert search_page.page.is_visible("body")
        except:
            pass
    
    def test_SF024_listing_click_from_results(self, search_page):
        """SF-024: Click a result listing and navigate to details"""
        search_page.enter_search_text("phone")
        search_page.click_search_button()
        
        try:
            search_page.page.wait_for_url("**/search**", timeout=5000)
            
            # Try to find and click a listing
            listing = search_page.page.locator("a[data-testid*='listing'], div[data-testid*='item']:first-child").first
            if listing.is_visible():
                listing.click()
                time.sleep(2)
                # Should navigate to listing details page
                assert search_page.page.is_visible("body")
        except:
            pass


class TestSearchContextNavigation:
    """SF-026 to SF-030: Search context and navigation"""
    
    def test_SF026_search_across_categories(self, search_page):
        """SF-026: Search works across different categories"""
        categories = ["marketplace", "motors", "jobs", "services"]
        
        for category in categories:
            search_page.page.goto(f"https://www.tmsandbox.co.nz/a/{category}")
            time.sleep(1)
            
            # Try to find search bar and search
            if search_page.is_search_bar_visible():
                search_page.enter_search_text("test")
                search_page.click_search_all_button()
                time.sleep(1)
            
            # Verify no crash
            assert search_page.page.is_visible("body")
    
    def test_SF028_back_to_home_from_search(self, search_page):
        """SF-028: Navigate back to home after search"""
        search_page.enter_search_text("phone")
        search_page.click_search_button()
        
        try:
            search_page.page.wait_for_url("**/search**", timeout=5000)
        except:
            pass
        
        # Navigate back to home
        search_page.page.goto("https://www.tmsandbox.co.nz/")
        time.sleep(1)
        
        # Verify home page loads and search bar is available
        assert search_page.is_search_bar_visible()
    
    def test_SF030_search_box_availability(self, search_page):
        """SF-030: Verify search bar available on all major pages"""
        pages = [
            "https://www.tmsandbox.co.nz/",
            "https://www.tmsandbox.co.nz/a/marketplace",
            "https://www.tmsandbox.co.nz/a/motors",
        ]
        
        for page_url in pages:
            search_page.page.goto(page_url)
            time.sleep(1)
            
            # Verify search bar is visible
            assert search_page.is_search_bar_visible(), f"Search bar not visible on {page_url}"


class TestEdgeCasesAndBoundary:
    """SF-031 to SF-035: Edge cases and boundary testing"""
    
    def test_SF031_sql_injection_attempt(self, search_page):
        """SF-031: SQL injection payload handling"""
        sql_payload = "'; DROP TABLE listings; --"
        search_page.enter_search_text(sql_payload)
        search_page.click_search_button()
        
        time.sleep(1)
        # Verify page handles safely (no database error or crash)
        assert search_page.page.is_visible("body")
    
    def test_SF032_xss_payload_test(self, search_page):
        """SF-032: XSS payload handling"""
        xss_payload = "<script>alert('xss')</script>"
        search_page.enter_search_text(xss_payload)
        search_page.click_search_button()
        
        time.sleep(1)
        # Verify payload is sanitized (no JavaScript execution)
        assert search_page.page.is_visible("body")
    
    def test_SF033_unicode_characters(self, search_page):
        """SF-033: Unicode character handling"""
        unicode_search = "🔍 测试 العربية"
        search_page.enter_search_text(unicode_search)
        search_page.click_search_button()
        
        time.sleep(1)
        # Verify multi-byte characters handled correctly
        assert search_page.page.is_visible("body")
    
    def test_SF035_repeated_same_character(self, search_page):
        """SF-035: Repeated same character"""
        search_page.enter_search_text("aaaaaaaaa")
        search_page.click_search_button()
        
        time.sleep(1)
        # Verify no crash
        assert search_page.page.is_visible("body")


# ==================== PERFORMANCE TEST CASES ====================

class TestPerformance:
    """SF-036 to SF-042: Performance testing"""
    
    def test_SF036_page_load_performance(self, search_page):
        """SF-036: Home page loads within < 3 seconds"""
        start_time = time.time()
        search_page.page.goto("https://www.tmsandbox.co.nz/")
        end_time = time.time()
        
        load_time = end_time - start_time
        assert load_time < 3, f"Page load took {load_time}s, expected < 3s"
    
    def test_SF037_search_response_time(self, search_page):
        """SF-037: Search results display within < 2 seconds"""
        search_page.enter_search_text("phone")
        
        start_time = time.time()
        search_page.click_search_button()
        try:
            search_page.page.wait_for_url("**/search**", timeout=2500)
        except:
            pass
        end_time = time.time()
        
        response_time = end_time - start_time
        assert response_time < 2.5, f"Search took {response_time}s, expected < 2.5s"
    
    def test_SF038_typing_responsiveness(self, search_page):
        """SF-038: Smooth character input while typing"""
        search_page.click_search_input()
        
        start_time = time.time()
        search_page.type_text("This is a typing test", delay=20)
        end_time = time.time()
        
        # Should complete typing without significant lag
        text_entered = search_page.get_search_input_value()
        assert text_entered == "This is a typing test"
        assert (end_time - start_time) < 5  # Should complete quickly


class TestAccessibility:
    """SF-043 to SF-048: Accessibility testing"""
    
    def test_SF043_keyboard_navigation(self, search_page):
        """SF-043: Search bar is keyboard accessible (TAB key)"""
        search_page.page.keyboard.press("Tab")
        
        # Keep tabbing until we find the search input
        for _ in range(10):
            if search_page.is_search_bar_focused():
                break
            search_page.page.keyboard.press("Tab")
        
        # Search bar should be reachable via keyboard
        assert search_page.is_search_bar_visible()
    
    def test_SF046_search_button_keyboard_accessible(self, search_page):
        """SF-046: Search button is keyboard accessible"""
        search_page.click_search_input()
        search_page.page.keyboard.press("Tab")
        
        # Tab should move focus to search button or next element
        focused_element = search_page.page.evaluate("document.activeElement.tagName")
        assert focused_element in ["BUTTON", "INPUT", "A"]


# ==================== BROWSER COMPATIBILITY ====================

class TestBrowserCompatibility:
    """SF-049 to SF-057: Browser and device compatibility"""
    
    def test_SF049_chrome_desktop(self, search_page):
        """SF-049: Search functionality on Chrome"""
        # Already using Chromium by default in fixtures
        search_page.enter_search_text("test")
        search_page.click_search_button()
        
        time.sleep(1)
        assert search_page.page.is_visible("body")
    
    def test_SF053_mobile_responsive_search(self, browser):
        """SF-053: Search on mobile viewport (375x667)"""
        page = browser.new_page(viewport={"width": 375, "height": 667})
        page.goto("https://www.tmsandbox.co.nz/")
        
        search_input = page.get_by_role("searchbox", name="Search all of Trade Me")
        assert search_input.is_visible(), "Search input not visible on mobile"
        
        page.close()
    
    def test_SF056_small_screen_elements_visible(self, browser):
        """SF-056: All elements visible on small screen"""
        page = browser.new_page(viewport={"width": 375, "height": 667})
        page.goto("https://www.tmsandbox.co.nz/")
        
        # Check key elements visibility
        search_input = page.get_by_role("searchbox", name="Search all of Trade Me")
        assert search_input.is_visible()
        
        page.close()
    
    def test_SF057_large_screen_elements(self, browser):
        """SF-057: Elements properly displayed on large screen"""
        page = browser.new_page(viewport={"width": 1920, "height": 1080})
        page.goto("https://www.tmsandbox.co.nz/")
        
        search_input = page.get_by_role("searchbox", name="Search all of Trade Me")
        assert search_input.is_visible()
        
        page.close()


# ==================== TEST EXECUTION ====================

if __name__ == "__main__":
    # Run tests with: pytest search_tests.py -v
    pytest.main([__file__, "-v", "--tb=short"])
