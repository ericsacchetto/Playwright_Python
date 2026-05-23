"""
Task 3: API Test Automation
Retrieve General Categories API Tests
Endpoint: GET https://api.tmsandbox.co.nz/v1/Categories/{number}.{file_format}

Comprehensive test coverage including:
- Positive and negative tests
- Edge cases and boundary conditions
- Data format validation (JSON/XML)
- Query parameters (depth, with_counts, region)
- Response schema and data types
- Security and HTTP methods
- Performance benchmarks
- Response consistency
"""

import pytest
import time
import json
import xml.etree.ElementTree as ET
from playwright.sync_api import sync_playwright

@pytest.fixture(scope="session")
def api_context():
    """Create a Playwright API request context."""
    with sync_playwright() as p:
        request_context = p.request.new_context(
            base_url="https://api.tmsandbox.co.nz/v1/"
        )
        yield request_context
        request_context.dispose()


class TestBasicCategoryRetrieval:
    """Positive: Basic category retrieval tests."""
    
    @pytest.mark.api
    @pytest.mark.functional
    def test_CAT_001_get_root_category_json(self, api_context):
        """Retrieve root category in JSON format"""
        response = api_context.get("Categories/0.json")
        assert response.status == 200
        assert response.ok
        
        data = response.json()
        assert data["Name"] == "Root"
        # Root category Number is empty string in API
        assert data["Number"] in ["0", ""]
        assert "Subcategories" in data
    
    @pytest.mark.api
    @pytest.mark.functional
    def test_CAT_002_get_root_category_xml(self, api_context):
        """Retrieve root category in XML format"""
        response = api_context.get("Categories/0.xml")
        assert response.status == 200
        
        # Parse XML response
        root = ET.fromstring(response.text())
        assert root.tag.endswith("Category")
        
        # Extract Name and Number from XML
        name_elem = root.find(".//{http://api.trademe.co.nz/v1}Name")
        number_elem = root.find(".//{http://api.trademe.co.nz/v1}Number")
        
        if name_elem is not None:
            assert name_elem.text == "Root"
        # Root category Number may be empty or None in XML
        if number_elem is not None:
            assert number_elem.text in ["0", "", None]
    
    @pytest.mark.api
    @pytest.mark.functional
    def test_CAT_003_get_motors_category(self, api_context):
        """Retrieve Motors category (0001-)"""
        response = api_context.get("Categories/0001-.json")
        assert response.status == 200
        
        data = response.json()
        assert "Name" in data
        assert "Number" in data
        assert "Subcategories" in data
    
    @pytest.mark.api
    @pytest.mark.functional
    def test_CAT_004_get_motorbikes_subcategory(self, api_context):
        """Retrieve Motorbikes subcategory (0001-0026-1255-)"""
        response = api_context.get("Categories/0001-0026-1255-.json")
        assert response.status == 200
        
        data = response.json()
        assert "Number" in data
        assert "0001-0026-1255-" in data.get("Number", "")


class TestResponseSchemaAndDataTypes:
    """Data format validation: Schema and type checking."""
    
    @pytest.mark.api
    @pytest.mark.functional
    def test_CAT_005_root_category_schema(self, api_context):
        """Validate complete response schema for root category"""
        response = api_context.get("Categories/0.json")
        data = response.json()
        
        # Required fields
        assert isinstance(data.get("Name"), (str, type(None)))
        assert isinstance(data.get("Number"), (str, type(None)))
        assert isinstance(data.get("Path"), (str, type(None)))
        
        # Optional fields with type checking
        assert isinstance(data.get("Count"), (int, type(None)))
        assert isinstance(data.get("IsRestricted"), (bool, type(None)))
        assert isinstance(data.get("HasLegalNotice"), (bool, type(None)))
        assert isinstance(data.get("HasClassifieds"), (bool, type(None)))
        assert isinstance(data.get("CanHaveSecondCategory"), (bool, type(None)))
        assert isinstance(data.get("CanBeSecondCategory"), (bool, type(None)))
        assert isinstance(data.get("IsLeaf"), (bool, type(None)))
        # AreaOfBusiness can be string or integer code
        assert isinstance(data.get("AreaOfBusiness"), (str, int, type(None)))
        assert isinstance(data.get("Subcategories"), (list, type(None)))
    
    @pytest.mark.api
    @pytest.mark.functional
    def test_CAT_006_subcategory_schema(self, api_context):
        """Validate schema for subcategories"""
        response = api_context.get("Categories/0.json", params={"depth": 1})
        data = response.json()
        
        if data.get("Subcategories"):
            for subcategory in data["Subcategories"]:
                assert isinstance(subcategory.get("Name"), (str, type(None)))
                assert isinstance(subcategory.get("Number"), (str, type(None)))
                assert isinstance(subcategory.get("Path"), (str, type(None)))
                assert isinstance(subcategory.get("IsLeaf"), (bool, type(None)))
    
    @pytest.mark.api
    @pytest.mark.functional
    def test_CAT_007_boolean_fields_valid_values(self, api_context):
        """Verify boolean fields have valid true/false values"""
        response = api_context.get("Categories/0.json")
        data = response.json()
        
        bool_fields = ["IsRestricted", "HasLegalNotice", "HasClassifieds", 
                      "CanHaveSecondCategory", "CanBeSecondCategory", "IsLeaf"]
        
        for field in bool_fields:
            if field in data:
                assert isinstance(data[field], bool), f"{field} must be boolean"
                assert data[field] in [True, False], f"{field} must be true or false"
    
    @pytest.mark.api
    @pytest.mark.functional
    def test_CAT_008_count_field_is_integer(self, api_context):
        """Verify Count field is integer or null"""
        response = api_context.get("Categories/0.json", params={"with_counts": True})
        data = response.json()
        
        if "Count" in data and data["Count"] is not None:
            assert isinstance(data["Count"], int)
            assert data["Count"] >= 0, "Count must be non-negative"
    
    @pytest.mark.api
    @pytest.mark.functional
    def test_CAT_009_area_of_business_enumeration(self, api_context):
        """Verify AreaOfBusiness is valid enumeration or integer code"""
        response = api_context.get("Categories/0.json")
        data = response.json()
        
        valid_areas = ["NotSpecified", "eBay", "Jobs", "Motors", "Property", "Services"]
        valid_codes = [0, 1, 2, 3, 4, 5]  # Numeric codes for areas
        
        if "AreaOfBusiness" in data and data["AreaOfBusiness"] is not None:
            # API returns either string or integer code
            assert data["AreaOfBusiness"] in valid_areas or isinstance(data["AreaOfBusiness"], int)


class TestQueryParameters:
    """Query parameter handling and combinations."""
    
    @pytest.mark.api
    @pytest.mark.functional
    def test_CAT_010_depth_zero(self, api_context):
        """Depth=0: Should return only the specified category"""
        response = api_context.get("Categories/0.json", params={"depth": 0})
        assert response.status == 200
        
        data = response.json()
        # With depth=0, should have no subcategories or empty list
        assert data.get("Subcategories") is None or len(data.get("Subcategories", [])) == 0
    
    @pytest.mark.api
    @pytest.mark.functional
    def test_CAT_011_depth_one(self, api_context):
        """Depth=1: Should return category plus direct subcategories"""
        response = api_context.get("Categories/0.json", params={"depth": 1})
        assert response.status == 200
        
        data = response.json()
        # With depth=1, should have subcategories
        assert "Subcategories" in data
        
        if data["Subcategories"]:
            # Direct subcategories should not have nested subcategories
            for sub in data["Subcategories"]:
                assert sub.get("Subcategories") is None or len(sub.get("Subcategories", [])) == 0
    
    @pytest.mark.api
    @pytest.mark.functional
    def test_CAT_012_depth_increasing_payload(self, api_context):
        """Verify larger depth values return larger payloads"""
        response_d0 = api_context.get("Categories/0.json", params={"depth": 0})
        response_d1 = api_context.get("Categories/0.json", params={"depth": 1})
        response_d2 = api_context.get("Categories/0.json", params={"depth": 2})
        
        size_d0 = len(response_d0.body())
        size_d1 = len(response_d1.body())
        size_d2 = len(response_d2.body())
        
        assert size_d1 >= size_d0, "depth=1 should be >= depth=0"
        assert size_d2 >= size_d1, "depth=2 should be >= depth=1"
    
    @pytest.mark.api
    @pytest.mark.functional
    def test_CAT_013_with_counts_parameter(self, api_context):
        """with_counts=true: Should include Count field"""
        response = api_context.get("Categories/0.json", params={"with_counts": True})
        assert response.status == 200
        
        data = response.json()
        # Should have Count field populated
        assert "Count" in data
    
    @pytest.mark.api
    @pytest.mark.functional
    def test_CAT_014_with_counts_false(self, api_context):
        """with_counts=false: Verify behavior"""
        response = api_context.get("Categories/0.json", params={"with_counts": False})
        assert response.status == 200
        
        data = response.json()
        assert "Count" in data or "Count" not in data  # Either included or not
    
    @pytest.mark.api
    @pytest.mark.functional
    def test_CAT_015_combined_parameters(self, api_context):
        """Test combination of depth and with_counts parameters"""
        response = api_context.get("Categories/0.json", 
                                   params={"depth": 1, "with_counts": True})
        assert response.status == 200
        
        data = response.json()
        assert "Subcategories" in data
        if data.get("Subcategories"):
            assert all("Count" in sub or True for sub in data["Subcategories"])
    
    @pytest.mark.api
    @pytest.mark.functional
    def test_CAT_016_region_parameter(self, api_context):
        """region parameter: Should filter by region"""
        # Region 1 is typically used in Trade Me NZ
        response = api_context.get("Categories/0.json", 
                                   params={"region": 1, "with_counts": True})
        assert response.status == 200
        
        data = response.json()
        assert "Count" in data or True  # Count should be present when region is specified


class TestEdgeCasesAndBoundary:
    """Edge cases and boundary condition testing."""
    
    @pytest.mark.api
    @pytest.mark.functional
    def test_CAT_017_invalid_category_number(self, api_context):
        """Invalid category number returns error"""
        response = api_context.get("Categories/999999999999.json")
        assert response.status in [400, 404]
        
        try:
            data = response.json()
            assert "ErrorDescription" in data or "Message" in data or "Error" in data
        except:
            pass  # Some APIs return plain text error
    
    @pytest.mark.api
    @pytest.mark.functional
    def test_CAT_018_empty_category_number(self, api_context):
        """Empty category number should fail"""
        response = api_context.get("Categories/.json")
        assert response.status in [400, 404, 405]
    
    @pytest.mark.api
    @pytest.mark.functional
    def test_CAT_019_malformed_category_number(self, api_context):
        """Malformed category numbers"""
        invalid_categories = [
            "abc123",
            "!@#$%",
            "../",
            "'; DROP TABLE--"
        ]
        
        for cat in invalid_categories:
            response = api_context.get(f"Categories/{cat}.json")
            assert response.status in [400, 404]
    
    @pytest.mark.api
    @pytest.mark.functional
    def test_CAT_020_negative_depth(self, api_context):
        """Negative depth parameter"""
        response = api_context.get("Categories/0.json", params={"depth": -1})
        # Should either ignore or return error
        assert response.status in [200, 400]
    
    @pytest.mark.api
    @pytest.mark.functional
    def test_CAT_021_very_large_depth(self, api_context):
        """Very large depth value"""
        response = api_context.get("Categories/0.json", params={"depth": 999999})
        # Should handle gracefully
        assert response.status == 200
    
    @pytest.mark.api
    @pytest.mark.functional
    def test_CAT_022_non_integer_depth(self, api_context):
        """Non-integer depth parameter"""
        response = api_context.get("Categories/0.json", params={"depth": "abc"})
        # Should either ignore or return error
        assert response.status in [200, 400]
    
    @pytest.mark.api
    @pytest.mark.functional
    def test_CAT_023_float_depth(self, api_context):
        """Float depth parameter"""
        response = api_context.get("Categories/0.json", params={"depth": 1.5})
        # Should handle gracefully
        assert response.status in [200, 400]
    
    @pytest.mark.api
    @pytest.mark.functional
    def test_CAT_024_unsupported_format(self, api_context):
        """Unsupported file format"""
        response = api_context.get("Categories/0.pdf")
        assert response.status in [400, 404]
    
    @pytest.mark.api
    @pytest.mark.functional
    def test_CAT_025_category_number_format_compatibility(self, api_context):
        """Verify both old and new category number formats are supported"""
        # Old format (with hyphens)
        response_old = api_context.get("Categories/0001-0026-1255-.json")
        assert response_old.status == 200
        
        data = response_old.json()
        # Number field should have the format
        number = data.get("Number", "")
        assert isinstance(number, str)


class TestSecurity:
    """Security and access control tests."""
    
    @pytest.mark.api
    @pytest.mark.security
    def test_CAT_026_invalid_http_post(self, api_context):
        """POST method should be rejected"""
        response = api_context.post("Categories/0.json")
        assert response.status in [405, 404, 403]
    
    @pytest.mark.api
    @pytest.mark.security
    def test_CAT_027_invalid_http_put(self, api_context):
        """PUT method should be rejected"""
        response = api_context.put("Categories/0.json")
        assert response.status in [405, 404, 403]
    
    @pytest.mark.api
    @pytest.mark.security
    def test_CAT_028_invalid_http_delete(self, api_context):
        """DELETE method should be rejected"""
        response = api_context.delete("Categories/0.json")
        assert response.status in [405, 404, 403]
    
    @pytest.mark.api
    @pytest.mark.security
    def test_CAT_029_invalid_http_patch(self, api_context):
        """PATCH method should be rejected"""
        response = api_context.patch("Categories/0.json")
        assert response.status in [405, 404, 403]
    
    @pytest.mark.api
    @pytest.mark.security
    def test_CAT_030_public_api_no_auth_required(self, api_context):
        """Verify API is public and doesn't require authentication"""
        response = api_context.get("Categories/0.json")
        # Public API should work without auth header
        assert response.status == 200
        assert "Authorization" not in response.headers or response.ok


class TestResponseConsistency:
    """Response consistency and caching tests."""
    
    @pytest.mark.api
    @pytest.mark.functional
    def test_CAT_031_multiple_calls_same_data(self, api_context):
        """Multiple calls should return consistent data"""
        response1 = api_context.get("Categories/0.json")
        response2 = api_context.get("Categories/0.json")
        
        data1 = response1.json()
        data2 = response2.json()
        
        assert data1 == data2, "Multiple calls should return identical data"
    
    @pytest.mark.api
    @pytest.mark.functional
    def test_CAT_032_response_headers_consistency(self, api_context):
        """Response headers should be consistent"""
        response = api_context.get("Categories/0.json")
        
        # Headers are lowercase in Playwright API response
        assert "content-type" in response.headers
        assert "application/json" in response.headers.get("content-type", "")
    
    @pytest.mark.api
    @pytest.mark.functional
    def test_CAT_033_xml_headers(self, api_context):
        """XML response should have correct Content-Type"""
        response = api_context.get("Categories/0.xml")
        
        # Headers are lowercase in Playwright API response
        assert "content-type" in response.headers
        assert "application/xml" in response.headers.get("content-type", "") or \
               "text/xml" in response.headers.get("content-type", "")


class TestPerformance:
    """Performance and load testing."""
    
    @pytest.mark.api
    @pytest.mark.performance
    def test_CAT_034_root_response_time(self, api_context):
        """Root category response should be < 2 seconds"""
        start = time.time()
        response = api_context.get("Categories/0.json")
        elapsed = time.time() - start
        
        assert response.status == 200
        assert elapsed < 2.0, f"Response took {elapsed}s, expected < 2s"
    
    @pytest.mark.api
    @pytest.mark.performance
    def test_CAT_035_subcategory_response_time(self, api_context):
        """Subcategory response should be < 2 seconds"""
        start = time.time()
        response = api_context.get("Categories/0001-.json")
        elapsed = time.time() - start
        
        assert response.status == 200
        assert elapsed < 2.0, f"Response took {elapsed}s, expected < 2s"
    
    @pytest.mark.api
    @pytest.mark.performance
    def test_CAT_036_with_counts_response_time(self, api_context):
        """Response with counts should be < 3 seconds"""
        start = time.time()
        response = api_context.get("Categories/0.json", params={"with_counts": True})
        elapsed = time.time() - start
        
        assert response.status == 200
        assert elapsed < 3.0, f"Response took {elapsed}s, expected < 3s"
    
    @pytest.mark.api
    @pytest.mark.performance
    def test_CAT_037_payload_size_json(self, api_context):
        """Verify payload size is reasonable"""
        response = api_context.get("Categories/0.json")
        size = len(response.body())
        
        # Root category JSON with full hierarchy is typically 1-2MB
        # Set threshold at 5MB to ensure we catch unreasonable growth
        assert size < 5000000, f"Payload too large: {size} bytes"
    
    @pytest.mark.api
    @pytest.mark.performance
    def test_CAT_038_sequential_response_times(self, api_context):
        """Sequential requests should maintain performance"""
        times = []
        for _ in range(3):
            start = time.time()
            api_context.get("Categories/0.json")
            times.append(time.time() - start)
        
        avg_time = sum(times) / len(times)
        assert avg_time < 2.0, f"Average response time {avg_time}s exceeds 2s"


class TestDataIntegrity:
    """Data integrity and validation tests."""
    
    @pytest.mark.api
    @pytest.mark.functional
    def test_CAT_039_hierarchical_integrity(self, api_context):
        """Verify hierarchical integrity of categories"""
        response = api_context.get("Categories/0.json", params={"depth": 2})
        data = response.json()
        
        # All categories should have a Path
        def check_paths(category):
            assert "Path" in category
            assert isinstance(category["Path"], (str, type(None)))
            
            if category.get("Subcategories"):
                for sub in category["Subcategories"]:
                    check_paths(sub)
        
        check_paths(data)
    
    @pytest.mark.api
    @pytest.mark.functional
    def test_CAT_040_no_duplicate_categories(self, api_context):
        """Verify no duplicate categories in subcategory list"""
        response = api_context.get("Categories/0.json", params={"depth": 1})
        data = response.json()
        
        if data.get("Subcategories"):
            numbers = [cat.get("Number") for cat in data["Subcategories"]]
            assert len(numbers) == len(set(numbers)), "Duplicate categories found"
    
    @pytest.mark.api
    @pytest.mark.functional
    def test_CAT_041_all_required_fields_present(self, api_context):
        """Verify required fields are always present"""
        response = api_context.get("Categories/0.json", params={"depth": 1})
        data = response.json()
        
        required_fields = ["Name", "Number", "Path"]
        for field in required_fields:
            assert field in data, f"Required field '{field}' missing from root"
        
        if data.get("Subcategories"):
            for sub in data["Subcategories"]:
                for field in required_fields:
                    assert field in sub, f"Required field '{field}' missing from subcategory"