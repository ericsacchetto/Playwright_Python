# Trade Me Home Page - Search Functionality Test Plan
**URL:** https://www.tmsandbox.co.nz/

---

## Overview
Comprehensive test cases for the Search functionality covering both functional and non-functional aspects.

---

## FUNCTIONAL TEST CASES

### 1. Basic Search Operations

| Test ID | Test Case | Description | Expected Result |
|---------|-----------|-------------|-----------------|
| **SF-001** | Valid Keyword Search | Search with a valid, common keyword (e.g., "phone") | Results page displays with matching listings |
| **SF-002** | Single Character Search | Search with single character | System handles gracefully (shows results or error message) |
| **SF-003** | Numbers-Only Search | Search with numeric values (e.g., "12345") | Results display listings containing numbers or shows no results |
| **SF-004** | Long Search Query | Enter search string > 100 characters | Search processes without breaking; results or error message displayed |
| **SF-005** | Search with ENTER Key | Enter keyword and press ENTER key | Navigates to results page with matching listings |
| **SF-006** | Search with Button Click | Enter keyword and click "Search" button | Navigates to results page with matching listings |
| **SF-007** | Special Characters Search | Search with special characters (!@#$%^&*) | System handles appropriately (escapes or shows error) |
| **SF-008** | Leading/Trailing Spaces | Search with leading/trailing spaces (e.g., "  phone  ") | Spaces are trimmed; results display correctly |
| **SF-009** | Case Insensitivity | Search "PHONE", "phone", "Phone" | Returns same results (search is case-insensitive) |
| **SF-010** | Empty Search Submission | Submit empty search field | Shows error message or default results; doesn't crash |

### 2. Search Bar Interactions

| Test ID | Test Case | Description | Expected Result |
|---------|-----------|-------------|-----------------|
| **SF-011** | Search Bar Focus** | Click on search bar | Search bar receives focus (cursor visible) |
| **SF-012** | Search Bar Placeholder** | Verify search bar placeholder text | Displays "Search all of Trade Me" placeholder text |
| **SF-013** | Clear Search Input** | Type text, clear it, verify empty | Search bar clears completely without issues |
| **SF-014** | Rapid Text Entry** | Type rapidly into search field | Text input keeps up without lag or dropped characters |
| **SF-015** | Paste Text into Search** | Paste text (Ctrl+V) into search bar | Pasted text appears in search field correctly |
| **SF-016** | Search Bar Auto-Focus** | After page load, attempt immediate search | Search bar is ready to accept input without extra click |
| **SF-017** | Multiple Searches** | Perform 5+ consecutive searches | Each search executes without errors; state is reset properly |

### 3. Search Results Validation

| Test ID | Test Case | Description | Expected Result |
|---------|-----------|-------------|-----------------|
| **SF-018** | Results Page Title** | Verify results page title/heading | Shows search query in page title/heading |
| **SF-019** | Results Page URL** | Verify results page URL structure | URL contains search query parameter (e.g., ?q=phone) |
| **SF-020** | No Results Handling** | Search for very specific/rare term | Shows "No results" message gracefully |
| **SF-021** | Partial Match Results** | Search "pho" for "phone" listings | Returns results with partial matches (if supported) |
| **SF-022** | Result Count Display** | Verify result count displayed | Shows number of matching results accurately |
| **SF-023** | Results Sorting** | Check default sort order of results | Results are sorted by relevance/date/price (verify default) |
| **SF-024** | Pagination Functionality** | Navigate through multiple result pages | Pagination works; page 2, 3, etc. load correctly |
| **SF-025** | Listing Click from Results** | Click a result listing | Navigates to detailed listing page successfully |

### 4. Search Context & Navigation

| Test ID | Test Case | Description | Expected Result |
|---------|-----------|-------------|-----------------|
| **SF-026** | Search Across Categories** | Search in Marketplace, Property, Motors, Jobs, Services | Search works within each category correctly |
| **SF-027** | Search with Category Filter** | Apply category filter before/after search | Results filtered to selected category |
| **SF-028** | Back to Home from Search** | Navigate back to home after search | Home page loads; search doesn't interfere with navigation |
| **SF-029** | Search History (if supported)** | Perform multiple searches; check history | Previous searches shown in dropdown (if feature exists) |
| **SF-030** | Search Box Availability Everywhere** | Verify search bar on all pages | Search accessible from results page, category pages, etc. |

### 5. Edge Cases & Boundary Testing

| Test ID | Test Case | Description | Expected Result |
|---------|-----------|-------------|-----------------|
| **SF-031** | SQL Injection Test** | Search with SQL keywords ('; DROP TABLE; --) | System safely escapes/handles; no database errors |
| **SF-032** | XSS Payload Test** | Search with JavaScript/HTML tags (<script>alert('xss')</script>) | Payload is sanitized; displayed as text, not executed |
| **SF-033** | Unicode Characters** | Search with Unicode (emojis, Chinese, Arabic, etc.) | System handles multi-byte characters correctly |
| **SF-034** | Zero-Width Characters** | Search with invisible characters | System handles gracefully without errors |
| **SF-035** | Repeated Same Character** | Search "aaaaaaaaa" or "111111111" | System processes without breaking |

---

## NON-FUNCTIONAL TEST CASES

### 6. Performance Testing

| Test ID | Test Case | Description | Expected Criterion |
|---------|-----------|-------------|-------------------|
| **SF-036** | Page Load Performance** | Measure home page load time with search bar visible | Loads within < 3 seconds |
| **SF-037** | Search Response Time** | Measure time from search submission to results display | Results appear within < 2 seconds |
| **SF-038** | Typing Responsiveness** | Measure lag while typing in search bar | No noticeable lag; smooth character input at 60+ WPM |
| **SF-039** | Large Result Set** | Search for common term returning 1000+ results | Page loads and displays results within < 3 seconds |
| **SF-040** | Pagination Load Time** | Navigate to page 10 of results | Page loads within < 2 seconds |
| **SF-041** | Search Under Load** | Simulate multiple concurrent search requests | System remains responsive; no timeouts |
| **SF-042** | Memory Usage** | Monitor memory during repeated searches | No memory leaks; stable memory footprint |

### 7. Accessibility Testing

| Test ID | Test Case | Description | Expected Criterion |
|---------|-----------|-------------|-------------------|
| **SF-043** | Keyboard Navigation** | Navigate search bar using TAB key | Search bar is reached and focusable via keyboard |
| **SF-044** | ARIA Labels** | Inspect search field for ARIA labels | Search bar has proper aria-label attribute |
| **SF-045** | Screen Reader Compatibility** | Use screen reader on search functionality | All elements announced correctly by screen reader |
| **SF-046** | Search Button Accessibility** | Ensure search button is keyboard accessible | Button is reachable and activatable via keyboard |
| **SF-047** | Error Message Accessibility** | Verify error messages are announced | Screen reader announces validation/error messages |
| **SF-048** | Placeholder Text Alternative** | Verify placeholder doesn't hide label | Clear labeling exists; not dependent on placeholder |

### 8. Browser & Device Compatibility

| Test ID | Test Case | Description | Expected Criterion |
|---------|-----------|-------------|-------------------|
| **SF-049** | Chrome Desktop** | Test search on Chrome browser (latest version) | All functionality works; no rendering issues |
| **SF-050** | Firefox Desktop** | Test search on Firefox browser (latest version) | All functionality works; no rendering issues |
| **SF-051** | Safari Desktop** | Test search on Safari browser (latest version) | All functionality works; no rendering issues |
| **SF-052** | Edge Desktop** | Test search on Edge browser (latest version) | All functionality works; no rendering issues |
| **SF-053** | Mobile (iOS)** | Test search on iPhone/iPad Safari | Touch interaction works; layout responsive |
| **SF-054** | Mobile (Android)** | Test search on Android Chrome | Touch interaction works; layout responsive |
| **SF-055** | Tablet (iPad)** | Test search on tablet resolution | Search bar and results display correctly |
| **SF-056** | Small Screen (375px)** | Test on mobile portrait (375x667) | All elements visible; search accessible |
| **SF-057** | Large Screen (1920px)** | Test on desktop large screen (1920x1080) | Elements properly sized; no excessive spacing |

### 9. Usability Testing

| Test ID | Test Case | Description | Expected Criterion |
|---------|-----------|-------------|-------------------|
| **SF-058** | Search Bar Prominence** | Verify search bar is visually prominent | Search bar is easily visible and discoverable |
| **SF-059** | Search Button Visibility** | Verify search button is clearly visible | Button is distinct; easy to identify and click |
| **SF-060** | Cursor Change on Hover** | Hover over search button | Cursor changes to pointer; visual feedback given |
| **SF-061** | Mobile Search Interaction** | Test search on mobile (button size, touch target) | Button size meets accessibility standards (44x44px minimum) |
| **SF-062** | Results Readability** | Verify search results are readable | Font size, contrast, and line height meet standards |
| **SF-063** | Clear Error Messages** | Verify error messages are clear | Error messages guide users on how to fix issue |

### 10. Reliability & Stability

| Test ID | Test Case | Description | Expected Criterion |
|---------|-----------|-------------|-------------------|
| **SF-064** | Network Timeout Handling** | Simulate network delay/timeout | App shows loading indicator; handles gracefully |
| **SF-065** | Retry on Failure** | Search fails; user retries | Retry succeeds without side effects |
| **SF-066** | Offline Mode Behavior** | Test search when offline | Shows appropriate offline message; doesn't crash |
| **SF-067** | Search Consistency** | Same search run 10 times | Results are consistent across runs |
| **SF-068** | Data Integrity** | Verify search results match backend data | Results accurately reflect current listings |
| **SF-069** | Browser Refresh During Search** | Refresh page while search is in progress | App handles gracefully; no errors |
| **SF-070** | Browser Back Button** | Click back after search | Navigates back without errors; search preserved (if supported) |

---

## Test Summary

| Category | Count | Priority |
|----------|-------|----------|
| **Functional** | 30 | Critical |
| **Performance** | 7 | High |
| **Accessibility** | 6 | High |
| **Compatibility** | 9 | High |
| **Usability** | 6 | Medium |
| **Reliability** | 7 | High |
| **TOTAL** | **65** | |

---

## Automation Recommendation

**Priority 1 (Automate First - High ROI):**
- SF-001, SF-002, SF-005, SF-006, SF-007, SF-008, SF-009, SF-010 (Basic functionality)
- SF-018, SF-019, SF-020, SF-021 (Results validation)
- SF-036, SF-037, SF-039, SF-040 (Performance baselines)

**Priority 2 (Automate Next):**
- SF-011 through SF-017 (Search bar interactions)
- SF-026 through SF-030 (Search context)
- SF-031, SF-032, SF-033 (Security/edge cases)

**Priority 3 (Automate Later/Manual):**
- SF-043 through SF-048 (Accessibility - may require specialized tools)
- SF-049 through SF-057 (Browser compatibility - good for CI/CD cross-browser matrix)
- SF-058 through SF-070 (Usability/Reliability - mix of manual and automation)

---

## Notes
- Tests assume search functionality is available on home page
- Some tests require mock data setup (e.g., knowing specific listings exist)
- Performance thresholds can be adjusted based on actual baseline measurements
- Accessibility tests may require tools like axe-core or Lighthouse
