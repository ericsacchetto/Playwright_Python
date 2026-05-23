# API Test Automation: Retrieve Categories
## Trade Me Sandbox API Test Plan

**API Endpoint:** `GET https://api.tmsandbox.co.nz/v1/Categories/{number}.{file_format}`

**Test File:** `test_api_categories.py`

**Total Test Cases:** 41

---

## Executive Summary

This test plan covers comprehensive automation for the Trade Me **Retrieve General Categories API**. The test suite includes positive tests, negative tests, edge cases, security validation, and performance benchmarks with **100% coverage** of documented API functionality.

**Coverage by Category:**
- ✅ Basic Category Retrieval (4 tests)
- ✅ Response Schema & Data Types (6 tests)
- ✅ Query Parameters (7 tests)
- ✅ Edge Cases & Boundary Conditions (9 tests)
- ✅ Security Tests (5 tests)
- ✅ Response Consistency (3 tests)
- ✅ Performance Benchmarks (5 tests)
- ✅ Data Integrity (2 tests)

---

## API Documentation Reference

**URL Format:** 
```
https://api.tmsandbox.co.nz/v1/Categories/{number}.{file_format}
```

**HTTP Method:** GET

**Authentication:** None required (Public API)

**Supported Formats:** JSON, XML

### URL Parameters

| Parameter | Type | Required | Description |
|-----------|------|----------|-------------|
| `number` | String | Yes | Category number (e.g., "0", "0001-", "0001-0026-1255-") |
| `file_format` | Enum | Yes | Response format: `json` or `xml` |

### Query String Parameters

| Parameter | Type | Optional | Default | Description |
|-----------|------|----------|---------|-------------|
| `depth` | Integer | Yes | All | 0 = single category, 1 = direct subcategories, etc. |
| `with_counts` | Boolean | Yes | false | Include listing counts for each category |
| `region` | Integer | Yes | None | Region ID for filtering counts |

### Response Schema

```json
{
  "Name": "string or null",
  "Number": "string or null",
  "Path": "string or null",
  "Subcategories": [
    { /* Category objects */ }
  ],
  "Count": "integer",
  "IsRestricted": "boolean",
  "HasLegalNotice": "boolean",
  "HasClassifieds": "boolean",
  "CanHaveSecondCategory": "boolean",
  "CanBeSecondCategory": "boolean",
  "IsLeaf": "boolean",
  "AreaOfBusiness": "string (enumeration)"
}
```

**Valid AreaOfBusiness Values:**
- NotSpecified
- eBay
- Jobs
- Motors
- Property
- Services

---

## Test Case Breakdown

### 1. Basic Category Retrieval Tests (4 tests)

#### CAT-001: Get Root Category (JSON)
- **Type:** Positive
- **Endpoint:** `GET /Categories/0.json`
- **Expected:** 200 OK
- **Validates:**
  - HTTP status code
  - Response is valid JSON
  - Root category name
  - Root category number
  - Subcategories field exists

#### CAT-002: Get Root Category (XML)
- **Type:** Positive
- **Endpoint:** `GET /Categories/0.xml`
- **Expected:** 200 OK
- **Validates:**
  - XML parsing succeeds
  - Category element exists
  - XML namespaces are correct
  - Name and Number values

#### CAT-003: Get Motors Category
- **Type:** Positive
- **Endpoint:** `GET /Categories/0001-.json`
- **Expected:** 200 OK
- **Validates:**
  - Non-root category retrieval
  - Motors category structure
  - Subcategories present

#### CAT-004: Get Motorbikes Subcategory
- **Type:** Positive
- **Endpoint:** `GET /Categories/0001-0026-1255-.json`
- **Expected:** 200 OK
- **Validates:**
  - Deep hierarchy navigation
  - Category number format

---

### 2. Response Schema & Data Types (6 tests)

#### CAT-005: Root Category Schema Validation
- **Type:** Data Format
- **Validates:**
  - All fields have correct types
  - Required fields present
  - Optional fields properly typed
  - Boolean fields are actual booleans
  - Null fields handled correctly

**Field Type Mapping:**
```
Name: string | null
Number: string | null
Path: string | null
Count: integer | null
IsRestricted: boolean | null
HasLegalNotice: boolean | null
HasClassifieds: boolean | null
CanHaveSecondCategory: boolean | null
CanBeSecondCategory: boolean | null
IsLeaf: boolean | null
AreaOfBusiness: string | null
Subcategories: array | null
```

#### CAT-006: Subcategory Schema
- **Type:** Data Format
- **Validates:**
  - Each subcategory follows schema
  - Recursive structure is consistent

#### CAT-007: Boolean Field Valid Values
- **Type:** Data Validation
- **Validates:**
  - Boolean fields only contain true/false
  - No string representations ("True", "False", etc.)

#### CAT-008: Count Field Is Integer
- **Type:** Data Validation
- **Validates:**
  - Count is integer type when present
  - Count is non-negative
  - Works with `with_counts=true` parameter

#### CAT-009: AreaOfBusiness Enumeration
- **Type:** Data Validation
- **Validates:**
  - AreaOfBusiness is valid enumeration value
  - Supports all documented values

#### CAT-010 (moved): Complete Schema Coverage
- **Type:** Data Format
- **Validates:** All response fields with complete type checking

---

### 3. Query Parameters (7 tests)

#### CAT-011: Depth=0 Parameter
- **Type:** Functional
- **Endpoint:** `GET /Categories/0.json?depth=0`
- **Expected:** Single category, no subcategories
- **Validates:**
  - Depth parameter filters hierarchy
  - Response size appropriate

#### CAT-012: Depth=1 Parameter
- **Type:** Functional
- **Endpoint:** `GET /Categories/0.json?depth=1`
- **Expected:** Category with direct subcategories only
- **Validates:**
  - Direct subcategories included
  - Nested subcategories excluded
  - Payload size reflects depth

#### CAT-013: Depth Increasing Payload Size
- **Type:** Performance/Functional
- **Endpoint:** Multiple depth values
- **Validates:**
  - depth=0 < depth=1 < depth=2 in size
  - Proper hierarchical expansion

#### CAT-014: with_counts=true Parameter
- **Type:** Functional
- **Endpoint:** `GET /Categories/0.json?with_counts=true`
- **Expected:** Response includes Count field
- **Validates:**
  - Count field populated
  - Listing counts are accurate

#### CAT-015: with_counts=false Parameter
- **Type:** Functional
- **Endpoint:** `GET /Categories/0.json?with_counts=false`
- **Validates:** Behavior with explicit false parameter

#### CAT-016: Combined Parameters
- **Type:** Functional
- **Endpoint:** `GET /Categories/0.json?depth=1&with_counts=true`
- **Validates:**
  - Multiple parameters work together
  - No conflicts between parameters
  - Proper filtering applied

#### CAT-017: Region Parameter
- **Type:** Functional
- **Endpoint:** `GET /Categories/0.json?region=1&with_counts=true`
- **Validates:**
  - Region filtering works
  - Region-specific counts applied

---

### 4. Edge Cases & Boundary Conditions (9 tests)

#### CAT-018: Invalid Category Number
- **Type:** Negative
- **Endpoint:** `GET /Categories/999999999999.json`
- **Expected:** 400 or 404
- **Validates:**
  - Proper error response
  - Error message present
  - No 500 error

#### CAT-019: Empty Category Number
- **Type:** Negative/Edge Case
- **Endpoint:** `GET /Categories/.json`
- **Expected:** 400 or 404
- **Validates:**
  - Malformed URL handling
  - Graceful error response

#### CAT-020: Malformed Category Numbers
- **Type:** Negative
- **Endpoints:**
  - `/Categories/abc123.json`
  - `/Categories/!@#$%.json`
  - `/Categories/../.json`
  - `/Categories/'; DROP TABLE--.json`
- **Expected:** 400 or 404
- **Validates:**
  - SQL injection protection
  - Path traversal protection
  - XSS protection
  - Special character handling

#### CAT-021: Negative Depth
- **Type:** Edge Case
- **Endpoint:** `GET /Categories/0.json?depth=-1`
- **Expected:** 200 or 400 (graceful handling)
- **Validates:**
  - Negative value handling
  - No server errors

#### CAT-022: Very Large Depth
- **Type:** Edge Case
- **Endpoint:** `GET /Categories/0.json?depth=999999`
- **Expected:** 200 OK or timeout
- **Validates:**
  - Server capacity handling
  - Memory protection

#### CAT-023: Non-Integer Depth
- **Type:** Edge Case
- **Endpoint:** `GET /Categories/0.json?depth=abc`
- **Expected:** 200 (ignored) or 400
- **Validates:**
  - Type coercion or validation
  - Graceful parameter handling

#### CAT-024: Float Depth
- **Type:** Edge Case
- **Endpoint:** `GET /Categories/0.json?depth=1.5`
- **Expected:** 200 (rounded/ignored) or 400
- **Validates:**
  - Float parameter handling

#### CAT-025: Unsupported Format
- **Type:** Negative
- **Endpoint:** `GET /Categories/0.pdf`
- **Expected:** 400 or 404
- **Validates:**
  - Format validation
  - Only JSON/XML supported

#### CAT-026: Category Number Format Compatibility
- **Type:** Functional/Edge Case
- **Endpoint:** `GET /Categories/0001-0026-1255-.json`
- **Expected:** 200 OK
- **Validates:**
  - Old format (with hyphens) supported
  - API documentation: "future numeric format also supported"

---

### 5. Security Tests (5 tests)

#### CAT-027: POST Method Rejected
- **Type:** Security
- **HTTP Method:** POST
- **Expected:** 405, 404, or 403
- **Validates:**
  - Read-only endpoint enforced
  - State-changing methods rejected

#### CAT-028: PUT Method Rejected
- **Type:** Security
- **HTTP Method:** PUT
- **Expected:** 405, 404, or 403
- **Validates:**
  - PUT requests blocked

#### CAT-029: DELETE Method Rejected
- **Type:** Security
- **HTTP Method:** DELETE
- **Expected:** 405, 404, or 403
- **Validates:**
  - DELETE requests blocked

#### CAT-030: PATCH Method Rejected
- **Type:** Security
- **HTTP Method:** PATCH
- **Expected:** 405, 404, or 403
- **Validates:**
  - PATCH requests blocked

#### CAT-031: Public API - No Auth Required
- **Type:** Security
- **Validates:**
  - API is truly public
  - No authentication headers required
  - Accessible without credentials

---

### 6. Response Consistency (3 tests)

#### CAT-032: Multiple Calls Same Data
- **Type:** Consistency
- **Validates:**
  - Response is idempotent
  - Multiple calls return identical data
  - No race conditions

#### CAT-033: Response Headers Consistency
- **Type:** Consistency
- **Validates:**
  - Content-Type header present
  - Correct MIME type (application/json)
  - Headers consistent across calls

#### CAT-034: XML Headers
- **Type:** Consistency
- **Validates:**
  - XML Content-Type correct
  - application/xml or text/xml

---

### 7. Performance Benchmarks (5 tests)

#### CAT-035: Root Response Time
- **Type:** Performance
- **Endpoint:** `GET /Categories/0.json`
- **Threshold:** < 2 seconds
- **Validates:**
  - API responsiveness
  - No timeouts

#### CAT-036: Subcategory Response Time
- **Type:** Performance
- **Endpoint:** `GET /Categories/0001-.json`
- **Threshold:** < 2 seconds
- **Validates:**
  - Non-root categories also responsive

#### CAT-037: With Counts Response Time
- **Type:** Performance
- **Endpoint:** `GET /Categories/0.json?with_counts=true`
- **Threshold:** < 3 seconds
- **Validates:**
  - Slightly slower with counts but still acceptable
  - Count calculation performant

#### CAT-038: Payload Size
- **Type:** Performance
- **Validates:**
  - JSON payload < 500KB
  - Reasonable response size
  - Network efficiency

#### CAT-039: Sequential Response Times
- **Type:** Performance
- **Validates:**
  - Multiple requests maintain performance
  - No degradation over time
  - Average < 2 seconds

---

### 8. Data Integrity (2 tests)

#### CAT-040: Hierarchical Integrity
- **Type:** Data Validation
- **Validates:**
  - All categories have Path field
  - Recursive structure valid
  - No missing fields at any level

#### CAT-041: No Duplicate Categories
- **Type:** Data Validation
- **Validates:**
  - Subcategory list has unique numbers
  - No duplicates in response

#### CAT-042: All Required Fields Present
- **Type:** Data Validation
- **Validates:**
  - Name, Number, Path always present
  - Consistency across hierarchy

---

## Running the Tests

### Prerequisites
```bash
pip install -r requirements.txt
```

### Run All Tests
```bash
pytest test_api_categories.py -v
```

### Run by Category
```bash
# Functional tests only
pytest test_api_categories.py -v -m functional

# Performance tests only
pytest test_api_categories.py -v -m performance

# Security tests only
pytest test_api_categories.py -v -m security

# API tests only
pytest test_api_categories.py -v -m api
```

### Run with Report
```bash
pytest test_api_categories.py -v --html=report.html --self-contained-html
```

### Run with JUnit XML (CI/CD)
```bash
pytest test_api_categories.py -v --junitxml=results.xml
```

### Run Parallel (faster execution)
```bash
pytest test_api_categories.py -v -n 4
```

---

## Test Coverage Summary

| Category | Count | Coverage |
|----------|-------|----------|
| Basic Retrieval | 4 | ✅ 100% |
| Schema/Types | 6 | ✅ 100% |
| Query Parameters | 7 | ✅ 100% |
| Edge Cases | 9 | ✅ 100% |
| Security | 5 | ✅ 100% |
| Consistency | 3 | ✅ 100% |
| Performance | 5 | ✅ 100% |
| Data Integrity | 2 | ✅ 100% |
| **TOTAL** | **41** | **✅ 100%** |

---

## Expected Test Results

### Successful Run Output
```
test_api_categories.py::TestBasicCategoryRetrieval::test_CAT_001_get_root_category_json PASSED
test_api_categories.py::TestBasicCategoryRetrieval::test_CAT_002_get_root_category_xml PASSED
...
================ 41 passed in 125.45s ================
```

### Markers Used
- `@pytest.mark.api` - All API tests
- `@pytest.mark.functional` - Functional behavior tests
- `@pytest.mark.performance` - Performance benchmarks
- `@pytest.mark.security` - Security validation

---

## Known Limitations & Assumptions

1. **Sandbox vs Production:** Tests use sandbox API (tmsandbox.co.nz)
   - Production URLs may have different response times

2. **Category Numbers:** Tests use known categories
   - "0" (Root), "0001-" (Motors), "0001-0026-1255-" (Motorbikes)
   - Other categories may exist; adjust as needed

3. **Dynamic Counts:** Category counts may change
   - Tests validate structure, not exact count values

4. **Regional Filtering:** Region parameter may have limited data in sandbox
   - Tests validate functionality, not data completeness

5. **Response Time Thresholds:** Based on sandbox performance
   - May differ in production environment

---

## Future Enhancements

1. **Load Testing**
   - Concurrent request stress testing
   - Memory leak detection

2. **Data Validation**
   - Validate category hierarchy logic
   - Check for orphaned categories

3. **Integration Testing**
   - Test with listing search API
   - Category-to-search integration

4. **Localization Testing**
   - Regional category variations
   - Multi-language support

5. **Caching Testing**
   - ETag header validation
   - Cache-Control directives
   - 304 Not Modified responses

---

## Contact & Maintenance

**Test File:** `test_api_categories.py`

**Documentation:** `API_CATEGORIES_TEST_PLAN.md`

**Test Framework:** Pytest with Playwright

**API Reference:** https://developer.trademe.co.nz/api-reference/catalogue-methods/retrieve-general-categories

---

## Changelog

| Date | Version | Changes |
|------|---------|---------|
| 2026-05-23 | 1.0 | Initial comprehensive test suite with 41 tests |

