# Trade Me Search Functionality - Automated Tests

## Overview
This project contains automated test cases for the Trade Me home page search functionality using **Playwright** and **pytest**. Tests cover both **functional** and **non-functional** aspects including:

- Basic search operations
- Search bar interactions
- Results validation
- Edge cases and security testing
- Performance testing
- Accessibility testing
- Browser compatibility
- Usability testing
- Reliability and stability

---

## Prerequisites

### System Requirements
- Python 3.8+
- Windows, macOS, or Linux
- Modern browser (Chrome, Firefox, Safari, or Edge)

### Installation Steps

#### 1. Clone or Navigate to Repository
```bash
cd *\Playwright_Python
```

#### 2. Create Virtual Environment (Recommended)
```bash
# Windows
python -m venv venv
venv\Scripts\activate

# macOS/Linux
python3 -m venv venv
source venv/bin/activate
```

#### 3. Install Dependencies
```bash
pip install -r requirements.txt
```

#### 4. Install Playwright Browsers
```bash
playwright install chromium
# Or install all browsers:
playwright install
```

---

## Running the Tests

### 1. Run All Tests
```bash
pytest test_search_functionality.py -v
```

### 2. Run Specific Test Class
```bash
# Test basic search operations
pytest test_search_functionality.py::TestBasicSearchOperations -v

# Test search bar interactions
pytest test_search_functionality.py::TestSearchBarInteractions -v

# Test results validation
pytest test_search_functionality.py::TestSearchResultsValidation -v
```

### 3. Run Specific Test Case
```bash
# Run single test
pytest test_search_functionality.py::TestBasicSearchOperations::test_SF001_valid_keyword_search -v
```

### 4. Run Tests in Parallel
```bash
pytest test_search_functionality.py -v -n 4
```

### 5. Run with Specific Markers
```bash
# Run functional tests only
pytest test_search_functionality.py -v -m functional

# Run performance tests
pytest test_search_functionality.py -v -m performance

# Run accessibility tests
pytest test_search_functionality.py -v -m accessibility
```

### 6. Run with Detailed Output
```bash
pytest test_search_functionality.py -v -s
```

### 7. Run and Generate HTML Report
```bash
pytest test_search_functionality.py -v --html=report.html --self-contained-html
```

### 8. Run with Timeout (60 seconds per test)
```bash
pytest test_search_functionality.py -v --timeout=60
```

---

## Test Coverage Summary

### Functional Tests (30 cases)
- **SF-001 to SF-010**: Basic search operations
- **SF-011 to SF-017**: Search bar interactions
- **SF-018 to SF-025**: Results validation
- **SF-026 to SF-030**: Context & navigation
- **SF-031 to SF-035**: Edge cases & security

### Performance Tests (7 cases)
- **SF-036 to SF-042**: Load times, response times, responsiveness

### Accessibility Tests (6 cases)
- **SF-043 to SF-048**: Keyboard navigation, ARIA labels, screen reader compatibility

### Browser Compatibility Tests (9 cases)
- **SF-049 to SF-057**: Chrome, Firefox, Safari, Edge, mobile, tablet, responsive design

---

## Test Case Breakdown

### Test Class Organization

| Class | Test IDs | Count | Focus |
|-------|----------|-------|-------|
| `TestBasicSearchOperations` | SF-001 to SF-010 | 10 | Core search functionality |
| `TestSearchBarInteractions` | SF-011 to SF-017 | 7 | UI interaction with search bar |
| `TestSearchResultsValidation` | SF-018 to SF-025 | 8 | Results page validation |
| `TestSearchContextNavigation` | SF-026 to SF-030 | 5 | Multi-page search scenarios |
| `TestEdgeCasesAndBoundary` | SF-031 to SF-035 | 5 | Security & edge case handling |
| `TestPerformance` | SF-036 to SF-042 | 7 | Performance metrics |
| `TestAccessibility` | SF-043 to SF-048 | 6 | Accessibility compliance |
| `TestBrowserCompatibility` | SF-049 to SF-057 | 9 | Cross-browser testing |

**Total: 57 automated tests**

---

## Page Object Model (POM)

The test suite uses the **Page Object Model** pattern for maintainability:

```python
class SearchPage:
    def __init__(self, page: Page):
        self.page = page
        self.search_input = page.locator('input[aria-label="Search all of Trade Me"]')
        self.search_button = page.locator('button:has-text("Search")')
    
    def enter_search_text(self, text: str):
        self.search_input.fill(text)
    
    def click_search_button(self):
        self.search_button.click()
```

**Benefits:**
- Centralized element locators
- Easy to maintain and update
- Reusable methods across tests
- Clear separation of concerns

---

## Fixtures and Setup

### Browser Fixture (Session-scoped)
- Created once per test session
- Shared across all tests
- Improves performance

### Page Fixture (Function-scoped)
- Created fresh for each test
- Navigates to home page
- Ensures clean state between tests

### SearchPage Fixture
- Wraps page in POM
- Provides convenient search methods

---

## Debugging Tests

### Run in Headed Mode (See Browser)
```bash
# Modify the fixture to use headless=False
browser = p.chromium.launch(headless=False)

# Then run tests
pytest test_search_functionality.py -v -s
```

### Enable Verbose Output
```bash
pytest test_search_functionality.py -v -s --tb=long
```

### Debug Single Test
```bash
# Run one test with print statements
pytest test_search_functionality.py::TestBasicSearchOperations::test_SF001_valid_keyword_search -v -s
```

### Inspect Page State
Add to test:
```python
print(search_page.page.url)
print(search_page.page.title())
print(search_page.page.content())
```

---

## CI/CD Integration

### GitHub Actions Example
```yaml
name: Search Tests

on: [push, pull_request]

jobs:
  test:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v3
      - uses: actions/setup-python@v4
        with:
          python-version: '3.11'
      
      - name: Install dependencies
        run: |
          pip install -r requirements.txt
          playwright install
      
      - name: Run tests
        run: pytest test_search_functionality.py -v
```

---

## Test Execution Best Practices

### 1. Test Isolation
Each test is independent and doesn't depend on others.

### 2. Clean State
Browser page is reset between tests via fixture.

### 3. Timeout Handling
Tests have 60-second timeout to prevent hanging.

### 4. Error Handling
Tests use try-except for network/timing variations.

### 5. Assertions
Clear assertions to identify failures quickly.

---

## Troubleshooting

### Issue: "Browser not found"
**Solution:**
```bash
playwright install chromium
```

### Issue: "Tests timeout"
**Solution:**
```bash
# Increase timeout in pytest.ini
timeout = 120
```

### Issue: "Locator not found"
**Solution:**
```bash
# Update selectors in SearchPage class based on actual page structure
# Use Playwright Inspector:
playwright codegen https://www.tmsandbox.co.nz/
```

### Issue: "Network errors"
**Solution:**
Tests handle network failures gracefully. Ensure:
- Internet connection is active
- Website is accessible
- VPN/Proxy not blocking access

---

## Performance Benchmarks

Current baseline expectations:
- **Page Load**: < 3 seconds
- **Search Response**: < 2 seconds
- **Typing Response**: No noticeable lag

Adjust thresholds in `TestPerformance` class as needed.

---

## Reporting

### View Test Results
```bash
# Summary output
pytest test_search_functionality.py -v

# Detailed report with HTML
pytest test_search_functionality.py --html=report.html --self-contained-html

# JUnit XML for CI/CD
pytest test_search_functionality.py --junitxml=results.xml
```

---

## Resources

- [Playwright Documentation](https://playwright.dev/python/)
- [Pytest Documentation](https://docs.pytest.org/)
- [Trade Me Sandbox](https://www.tmsandbox.co.nz/)

---

## Support

For issues or questions:
1. Check test output for error messages
2. Review test case comments
3. Refer to `search_functionality_test_plan.md` for test specifications
4. Consult Playwright and Pytest documentation

---

## Notes

- Tests are designed for the Trade Me sandbox environment
- Some tests may fail due to dynamic page structure changes
- Update locators in `SearchPage` class if page structure changes
- Consider adding more assertions based on actual requirements
- Performance thresholds can be adjusted based on actual environment
