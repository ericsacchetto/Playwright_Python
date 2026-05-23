#!/usr/bin/env python
"""
Trade Me Search Functionality - Test Execution Script
Run different test suites with this convenient script.

Usage:
    python run_tests.py all          # Run all tests
    python run_tests.py smoke        # Run smoke tests (basic operations)
    python run_tests.py functional   # Run all functional tests
    python run_tests.py performance  # Run performance tests
    python run_tests.py accessibility # Run accessibility tests
    python run_tests.py compatibility # Run browser compatibility tests
    python run_tests.py api          # Run API tests
    python run_tests.py report       # Run all tests and generate HTML report
"""

import sys
import subprocess
import os
from datetime import datetime


class TestRunner:
    """Helper class to run different test suites."""
    
    BASE_COMMAND = ["pytest", "test_search_functionality.py", "-v"]
    
    def __init__(self):
        self.timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    
    def run_command(self, cmd):
        """Execute a command and display output."""
        print(f"\n{'='*70}")
        print(f"Executing: {' '.join(cmd)}")
        print(f"{'='*70}\n")
        
        result = subprocess.run(cmd)
        return result.returncode == 0
    
    def run_all(self):
        """Run all tests."""
        cmd = self.BASE_COMMAND + ["-m", "not skipped"]
        return self.run_command(cmd)
    
    def run_basic_operations(self):
        """Run basic search operations (SF-001 to SF-010)."""
        print("\n🔍 Running Basic Search Operations Tests (SF-001 to SF-010)")
        cmd = self.BASE_COMMAND + ["::TestBasicSearchOperations"]
        return self.run_command(cmd)
    
    def run_search_bar_interactions(self):
        """Run search bar interaction tests (SF-011 to SF-017)."""
        print("\n🎯 Running Search Bar Interaction Tests (SF-011 to SF-017)")
        cmd = self.BASE_COMMAND + ["::TestSearchBarInteractions"]
        return self.run_command(cmd)
    
    def run_results_validation(self):
        """Run results validation tests (SF-018 to SF-025)."""
        print("\n📊 Running Results Validation Tests (SF-018 to SF-025)")
        cmd = self.BASE_COMMAND + ["::TestSearchResultsValidation"]
        return self.run_command(cmd)
    
    def run_edge_cases(self):
        """Run edge case tests (SF-031 to SF-035)."""
        print("\n⚠️  Running Edge Cases & Boundary Tests (SF-031 to SF-035)")
        cmd = self.BASE_COMMAND + ["::TestEdgeCasesAndBoundary"]
        return self.run_command(cmd)
    
    def run_performance(self):
        """Run performance tests (SF-036 to SF-042)."""
        print("\n⚡ Running Performance Tests (SF-036 to SF-042)")
        cmd = self.BASE_COMMAND + ["::TestPerformance"]
        return self.run_command(cmd)
    
    def run_accessibility(self):
        """Run accessibility tests (SF-043 to SF-048)."""
        print("\n♿ Running Accessibility Tests (SF-043 to SF-048)")
        cmd = self.BASE_COMMAND + ["::TestAccessibility"]
        return self.run_command(cmd)
    
    def run_compatibility(self):
        """Run browser compatibility tests (SF-049 to SF-057)."""
        print("\n🌐 Running Browser Compatibility Tests (SF-049 to SF-057)")
        cmd = self.BASE_COMMAND + ["::TestBrowserCompatibility"]
        return self.run_command(cmd)
    
    def run_api_tests(self):
        """Run API tests."""
        print("\n🔌 Running API Tests (Retrieve Categories)")
        cmd = ["pytest", "test_api_categories.py", "-v"]
        return self.run_command(cmd)
    
    def run_functional(self):
        """Run all functional tests (SF-001 to SF-035)."""
        print("\n🧪 Running All Functional Tests (SF-001 to SF-035)")
        suites = [
            self.run_basic_operations,
            self.run_search_bar_interactions,
            self.run_results_validation,
            self.run_edge_cases,
        ]
        
        results = []
        for suite in suites:
            results.append(suite())
        
        return all(results)
    
    def run_with_report(self):
        """Run all tests and generate HTML report."""
        print("\n📈 Running All Tests with HTML Report Generation")
        
        # First install pytest-html if not already installed
        print("Installing pytest-html...")
        subprocess.run([sys.executable, "-m", "pip", "install", "-q", "pytest-html"])
        
        # Run tests with HTML report
        report_name = f"report_{self.timestamp}.html"
        cmd = self.BASE_COMMAND + [
            f"--html={report_name}",
            "--self-contained-html",
            "--junitxml=results.xml"
        ]
        
        success = self.run_command(cmd)
        
        if success:
            print(f"\n✅ Report generated: {report_name}")
            print(f"   JUnit XML: results.xml")
        
        return success
    
    def run_parallel(self, processes=4):
        """Run tests in parallel."""
        print(f"\n⚙️  Running Tests in Parallel ({processes} processes)")
        
        # First install pytest-xdist if not already installed
        print("Installing pytest-xdist...")
        subprocess.run([sys.executable, "-m", "pip", "install", "-q", "pytest-xdist"])
        
        cmd = self.BASE_COMMAND + ["-n", str(processes)]
        return self.run_command(cmd)
    
    def run_headed(self):
        """Run tests in headed mode (see browser)."""
        print("\n👀 Running Tests in Headed Mode (Browser Visible)")
        cmd = self.BASE_COMMAND + ["--headed"]
        return self.run_command(cmd)
    
    def print_menu(self):
        """Print the execution menu."""
        menu = """
╔════════════════════════════════════════════════════════════════════╗
║     Trade Me Search Functionality - Test Execution Menu           ║
╚════════════════════════════════════════════════════════════════════╝

Usage: python run_tests.py [option]

TEST SUITES:
  all              Run all 57 tests
  basic            Basic Search Operations (SF-001 to SF-010) - 10 tests
  interactions     Search Bar Interactions (SF-011 to SF-017) - 7 tests
  results          Results Validation (SF-018 to SF-025) - 8 tests
  edge             Edge Cases & Boundary (SF-031 to SF-035) - 5 tests
  performance      Performance Tests (SF-036 to SF-042) - 7 tests
  accessibility    Accessibility Tests (SF-043 to SF-048) - 6 tests
  compatibility    Browser Compatibility (SF-049 to SF-057) - 9 tests
  api              API Tests for Retrieve Categories (Task 3)

COMBINED SUITES:
  functional       All Functional Tests (SF-001 to SF-035) - 30 tests
  nonfunctional    All Non-Functional Tests (SF-036+) - 27 tests

SPECIAL OPTIONS:
  report           Run all tests and generate HTML report
  parallel         Run all tests in parallel (4 processes)
  headed           Run all tests in headed mode (see browser)

EXAMPLES:
  python run_tests.py all
  python run_tests.py performance
  python run_tests.py report
  python run_tests.py parallel

╔════════════════════════════════════════════════════════════════════╗
"""
        print(menu)


def main():
    """Main entry point."""
    runner = TestRunner()
    
    if len(sys.argv) < 2:
        runner.print_menu()
        print("\n⚠️  No option provided. Using 'all' as default...\n")
        option = "all"
    else:
        option = sys.argv[1].lower()
    
    # Run appropriate test suite
    options = {
        "all": runner.run_all,
        "basic": runner.run_basic_operations,
        "interactions": runner.run_search_bar_interactions,
        "results": runner.run_results_validation,
        "edge": runner.run_edge_cases,
        "performance": runner.run_performance,
        "accessibility": runner.run_accessibility,
        "compatibility": runner.run_compatibility,
        "api": runner.run_api_tests,
        "functional": runner.run_functional,
        "report": runner.run_with_report,
        "parallel": lambda: runner.run_parallel(4),
        "headed": runner.run_headed,
        "help": runner.print_menu,
    }
    
    if option not in options:
        print(f"❌ Invalid option: {option}")
        runner.print_menu()
        sys.exit(1)
    
    print(f"Starting test execution at {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    
    success = options[option]()
    
    print(f"\n{'='*70}")
    if success:
        print("✅ All tests passed!")
    else:
        print("❌ Some tests failed. Check output above for details.")
    print(f"{'='*70}\n")
    
    sys.exit(0 if success else 1)


if __name__ == "__main__":
    main()
