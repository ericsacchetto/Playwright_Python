# Trade Me Home Page - Test Cases
**URL:** https://www.tmsandbox.co.nz/

---

## Test Cases by Suite

### 1. SMOKE TESTS (Critical functionality - must pass always)

| Test Case | Description | Test Suite | Rationale |
|-----------|-------------|-----------|-----------|
| **TC-HP-001: Page Load & Title Verification** | Verify home page loads successfully and displays correct page title "Buy & Sell on NZ's #1 Auction & Classifieds Site \| Trade Me" | Smoke | Critical - validates basic page functionality and availability |
| **TC-HP-002: Header Navigation Display** | Verify header with Trade Me logo, navigation menu, and user action buttons (Sign up/Log in) are visible | Smoke | Critical - core UI elements must be present and accessible |
| **TC-HP-003: Search Bar Visibility & Functionality** | Verify main search bar is visible and accepts text input without errors | Smoke | Critical - primary user interaction feature on home page |
| **TC-HP-004: Category Verticals Display** | Verify all 5 main category buttons (Marketplace, Property, Motors, Jobs, Services) are visible and clickable | Smoke | Critical - main navigation paths for users |
| **TC-HP-005: Login Button Accessibility** | Verify "Log in" button is accessible and clickable in header | Smoke | Critical - key user action for returning users |

---

### 2. SANITY TESTS (Core features working as expected)

| Test Case | Description | Test Suite | Rationale |
|-----------|-------------|-----------|-----------|
| **TC-HP-006: Search Functionality** | Perform search with valid keyword + ENTER and verify results display without errors | Sanity | Essential user workflow - search is primary feature |
| **TC-HP-007: Search Button Click** | Verify "Search" button submission works and navigates to results page | Sanity | Core search flow validation |
| **TC-HP-008: Marketplace Category Navigation** | Click "Marketplace" vertical and verify navigation to marketplace page | Sanity | Key category navigation path |
| **TC-HP-009: Property Category Navigation** | Click "Property" vertical and verify navigation to property page | Sanity | Key category navigation path |
| **TC-HP-010: Motors Category Navigation** | Click "Motors" vertical and verify navigation to motors page | Sanity | Key category navigation path |
| **TC-HP-011: Jobs Category Navigation** | Click "Jobs" vertical and verify navigation to jobs page | Sanity | Key category navigation path |
| **TC-HP-012: Services Category Navigation** | Click "Services" vertical and verify navigation to services page | Sanity | Key category navigation path |
| **TC-HP-013: Categories Dropdown** | Click "Categories" button and verify dropdown menu displays all categories | Sanity | Alternative navigation method |
| **TC-HP-014: Watchlist Link** | Click "Watchlist" link and verify navigation to watchlist page | Sanity | Important user feature |
| **TC-HP-015: Favourites Link** | Click "Favourites" link and verify navigation to favourites page | Sanity | Important user feature |
| **TC-HP-016: Start a Listing Link** | Click "Start a listing" button and verify navigation to listing creation page | Sanity | Core user action for sellers |
| **TC-HP-017: Sign Up Link** | Click "Sign up" link and verify navigation to registration page | Sanity | Key user onboarding path |
| **TC-HP-018: Logo Navigation** | Click Trade Me logo and verify it returns to home page | Sanity | Standard navigation behavior |
| **TC-HP-019: Trending Categories Display** | Verify "Trending Categories" section displays with category cards and titles | Sanity | Content display validation |
| **TC-HP-020: Featured Listings Display** | Verify featured/reserve listings section displays items with images, titles, and prices | Sanity | Core content display feature |
| **TC-HP-021: Listing Click Navigation** | Click on a listing item and verify navigation to listing details page | Sanity | Core user interaction |

---

### 3. INTEGRATION TESTS (Component interactions & workflows)

| Test Case | Description | Test Suite | Rationale |
|-----------|-------------|-----------|-----------|
| **TC-HP-022: Search with Category Filter** | Use search bar and verify it works across different category verticals | Integration | Validates search integration across all categories |
| **TC-HP-023: Navigation Flow: Home → Category → Results** | Complete flow from home page to category to listing results | Integration | Multi-step user journey validation |
| **TC-HP-024: Advertisement Banner Display** | Verify promotional advertisement banner displays correctly and is clickable | Integration | Third-party ad integration validation |
| **TC-HP-025: Footer Link Display** | Verify footer contains links to key sections (Marketplace, Property, Motors, Jobs, Services, Community) | Integration | Footer integration and navigation |
| **TC-HP-026: Footer Links Navigation** | Click footer links and verify correct page navigation | Integration | Footer functionality across categories |
| **TC-HP-027: Social Media Links** | Verify social media icons (Facebook, Instagram, TikTok, YouTube) are present in footer | Integration | Third-party integration verification |
| **TC-HP-028: Mobile Menu Responsiveness** | Verify navigation menu collapses and expands properly on mobile view | Integration | Responsive design integration |
| **TC-HP-029: Search Persistence** | Perform search from different entry points (header, category pages) and verify consistency | Integration | Cross-component search functionality |

---

### 4. FULL REGRESSION TESTS (Comprehensive feature coverage)

| Test Case | Description | Test Suite | Rationale |
|-----------|-------------|-----------|-----------|
| **TC-HP-030: Empty Search Submission** | Submit empty search and verify page handles gracefully with error or default results | Regression | Edge case handling |
| **TC-HP-031: Special Characters in Search** | Search with special characters and verify appropriate error handling or results | Regression | Input validation and robustness |
| **TC-HP-032: Long Search Query** | Enter very long search string and verify system handles without breaking | Regression | Input boundary testing |
| **TC-HP-033: Rapid Category Clicks** | Rapidly click multiple category buttons and verify no errors or page crashes | Regression | System stability under stress |
| **TC-HP-034: Page Responsiveness - Desktop** | Verify all elements properly aligned and visible on desktop resolution (1920x1080) | Regression | Desktop layout validation |
| **TC-HP-035: Page Responsiveness - Tablet** | Verify all elements properly aligned and visible on tablet resolution (768x1024) | Regression | Tablet layout validation |
| **TC-HP-036: Page Responsiveness - Mobile** | Verify all elements properly aligned and visible on mobile resolution (375x667) | Regression | Mobile layout validation |
| **TC-HP-037: Browser Compatibility - Chrome** | Verify home page renders correctly in Chrome browser | Regression | Cross-browser compatibility |
| **TC-HP-038: Browser Compatibility - Firefox** | Verify home page renders correctly in Firefox browser | Regression | Cross-browser compatibility |
| **TC-HP-039: Browser Compatibility - Safari** | Verify home page renders correctly in Safari browser | Regression | Cross-browser compatibility |
| **TC-HP-040: Browser Compatibility - Edge** | Verify home page renders correctly in Edge browser | Regression | Cross-browser compatibility |
| **TC-HP-041: Page Load Performance** | Verify page loads within acceptable time frame (< 3 seconds) | Regression | Performance baseline |
| **TC-HP-042: Image Loading** | Verify all images (logo, category icons, listings, ads) load without broken links | Regression | Content integrity |
| **TC-HP-043: CSS Styling Consistency** | Verify buttons, links, and text display with correct styling and colors | Regression | Visual design compliance |
| **TC-HP-044: Link Validity** | Verify all links in navigation and footer don't return 404 or 500 errors | Regression | Content availability |
| **TC-HP-045: Accessibility - Keyboard Navigation** | Verify all interactive elements are accessible via keyboard (Tab, Enter) | Regression | Accessibility compliance |
| **TC-HP-046: Accessibility - Screen Reader** | Verify page elements have proper ARIA labels and alt text for screen readers | Regression | Accessibility compliance |
| **TC-HP-047: Page Back Button** | Use browser back button and verify it navigates correctly from linked pages | Regression | Browser history handling |
| **TC-HP-048: Page Refresh** | Refresh home page multiple times and verify consistent content display | Regression | Session stability |
| **TC-HP-049: Trending Categories Sorting** | Verify trending categories are displayed in correct order/priority | Regression | Content ordering validation |
| **TC-HP-050: Duplicate Listing Check** | Verify no duplicate listings are shown in featured section | Regression | Data quality check |

---

## Test Suite Summary

### Automation Priorities

| Suite | Test Count | Automation Importance | Estimated Effort |
|-------|-----------|----------------------|------------------|
| **Smoke** | 5 | Critical - Run before every release | Low |
| **Sanity** | 16 | High - Run on every code change | Low-Medium |
| **Integration** | 9 | Medium - Run daily in CI/CD | Medium |
| **Regression** | 21 | Medium-High - Run weekly or before major releases | Medium-High |
| **TOTAL** | **51** | | |

### Recommended Automation Strategy

**Phase 1 (Priority):** Automate all Smoke + Sanity tests (21 tests)
- These cover critical paths and core functionality
- Quick execution time (< 2 minutes)
- High ROI for bug detection

**Phase 2 (Standard):** Automate Integration tests (9 tests)
- Multi-step workflow validation
- Moderate execution time (5-10 minutes)
- Good coverage of feature interactions

**Phase 3 (Extended):** Automate selected Regression tests (15-20 tests)
- Focus on: responsive design, browser compatibility, accessibility, performance
- Extended execution time (15-30 minutes)
- Run on demand or scheduled (nightly/weekly)

---

## Notes

- All tests assume the URL https://www.tmsandbox.co.nz/ is accessible
- Tests are for functional validation; performance and load testing would require separate test cases
- Accessibility tests may require additional tools (e.g., axe-core, Lighthouse)
- API-level tests for data retrieval and backend interactions are not included in UI test cases
