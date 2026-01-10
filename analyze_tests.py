#!/usr/bin/env python3
"""
Analyze poker bot test suite statistics.

This script analyzes the test suite and generates a comprehensive report including:
- Number of test files and test methods
- Breakpoint count
- Test organization
- Coverage of scenarios
- Suggestions for improvements
"""

import os
import re
from pathlib import Path
from collections import defaultdict, Counter
from typing import Dict, List, Tuple


class TestAnalyzer:
    def __init__(self, test_dirs: List[str]):
        self.test_dirs = test_dirs
        self.test_files = []
        self.stats = defaultdict(int)
        self.scenarios = []
        self.issues = []
        
    def find_test_files(self):
        """Find all test files"""
        for test_dir in self.test_dirs:
            if not os.path.exists(test_dir):
                continue
            for root, dirs, files in os.walk(test_dir):
                for file in files:
                    if file.startswith('test_') and file.endswith('.py'):
                        self.test_files.append(Path(root) / file)
    
    def analyze_file(self, filepath: Path) -> Dict:
        """Analyze a single test file"""
        try:
            with open(filepath, 'r', encoding='utf-8') as f:
                content = f.read()
        except:
            return {}
        
        analysis = {
            'path': filepath,
            'test_methods': 0,
            'breakpoints': 0,
            'has_docstrings': 0,
            'scenarios': [],
            'markers': [],
            'lines': 0,
        }
        
        # Count test methods
        test_method_pattern = r'def (test_\w+)\('
        test_methods = re.findall(test_method_pattern, content)
        analysis['test_methods'] = len(test_methods)
        
        # Count breakpoints
        breakpoint_pattern = r'^\s*breakpoint\(\)'
        analysis['breakpoints'] = len(re.findall(breakpoint_pattern, content, re.MULTILINE))
        
        # Find scenario references
        scenario_pattern = r'(bot_run\d+_scenario\d+|new_bot_run\d+_scenario\d+|old_bot_run\d+_scenario\d+|dr\d+_scenario\d+|rr\d+_scenario\d+)'
        scenarios = re.findall(scenario_pattern, content)
        analysis['scenarios'] = list(set(scenarios))
        
        # Find pytest markers
        marker_pattern = r'@pytest\.mark\.(\w+)'
        markers = re.findall(marker_pattern, content)
        analysis['markers'] = list(set(markers))
        
        # Count lines
        analysis['lines'] = len(content.split('\n'))
        
        # Check for docstrings on test methods
        # Simple heuristic: look for """ after def test_
        docstring_pattern = r'def test_\w+\([^)]*\):\s*"""'
        analysis['has_docstrings'] = len(re.findall(docstring_pattern, content))
        
        return analysis
    
    def analyze_all(self):
        """Analyze all test files"""
        print("Analyzing test suite...")
        
        file_analyses = []
        for filepath in self.test_files:
            analysis = self.analyze_file(filepath)
            if analysis:
                file_analyses.append(analysis)
        
        return file_analyses
    
    def generate_report(self, analyses: List[Dict]):
        """Generate comprehensive report"""
        
        print("\n" + "=" * 80)
        print("POKER BOT TEST SUITE ANALYSIS")
        print("=" * 80)
        
        # Overall statistics
        total_test_methods = sum(a['test_methods'] for a in analyses)
        total_breakpoints = sum(a['breakpoints'] for a in analyses)
        total_lines = sum(a['lines'] for a in analyses)
        files_with_breakpoints = sum(1 for a in analyses if a['breakpoints'] > 0)
        
        print("\n📊 OVERALL STATISTICS")
        print("-" * 80)
        print(f"Test files: {len(analyses)}")
        print(f"Test methods: {total_test_methods}")
        print(f"Total lines of test code: {total_lines:,}")
        print(f"Average tests per file: {total_test_methods / len(analyses):.1f}")
        print(f"Average lines per file: {total_lines / len(analyses):.0f}")
        
        # Breakpoint statistics
        print("\n⚠️  BREAKPOINT ANALYSIS")
        print("-" * 80)
        print(f"Files with breakpoints: {files_with_breakpoints} / {len(analyses)}")
        print(f"Total breakpoints: {total_breakpoints}")
        print(f"Tests with breakpoints: ~{total_breakpoints} (assuming 1 per test)")
        print(f"Percentage of tests with breakpoints: {(total_breakpoints / total_test_methods * 100):.1f}%")
        
        if files_with_breakpoints > 0:
            self.issues.append(
                f"⚠️  {files_with_breakpoints} files contain breakpoints - prevents automated testing"
            )
        
        # Scenario coverage
        all_scenarios = []
        for a in analyses:
            all_scenarios.extend(a['scenarios'])
        
        unique_scenarios = set(all_scenarios)
        
        print("\n🎯 SCENARIO COVERAGE")
        print("-" * 80)
        print(f"Total scenario references: {len(all_scenarios)}")
        print(f"Unique scenarios: {len(unique_scenarios)}")
        
        # Categorize scenarios
        scenario_types = Counter()
        for scenario in unique_scenarios:
            if scenario.startswith('new_bot_run'):
                scenario_types['new_bot_run'] += 1
            elif scenario.startswith('old_bot_run'):
                scenario_types['old_bot_run'] += 1
            elif scenario.startswith('bot_run'):
                scenario_types['bot_run'] += 1
            elif scenario.startswith('dr'):
                scenario_types['dr'] += 1
            elif scenario.startswith('rr'):
                scenario_types['rr'] += 1
        
        print("\nScenario types:")
        for stype, count in sorted(scenario_types.items()):
            print(f"  - {stype}: {count} scenarios")
        
        # Test organization
        print("\n📁 TEST ORGANIZATION")
        print("-" * 80)
        
        # Count by street
        flop_tests = sum(1 for a in analyses if 'flop' in str(a['path']).lower())
        turn_tests = sum(1 for a in analyses if 'turn' in str(a['path']).lower())
        river_tests = sum(1 for a in analyses if 'river' in str(a['path']).lower())
        
        print(f"Flop test files: {flop_tests}")
        print(f"Turn test files: {turn_tests}")
        print(f"River test files: {river_tests}")
        
        # Marker analysis
        all_markers = []
        for a in analyses:
            all_markers.extend(a['markers'])
        
        marker_count = len(set(all_markers))
        print(f"\nPytest markers in use: {marker_count}")
        
        if marker_count == 0:
            self.issues.append(
                "⚠️  No pytest markers found - tests cannot be filtered by category"
            )
        
        # Documentation
        total_docstrings = sum(a['has_docstrings'] for a in analyses)
        docstring_percentage = (total_docstrings / total_test_methods * 100) if total_test_methods > 0 else 0
        
        print("\n📝 DOCUMENTATION")
        print("-" * 80)
        print(f"Tests with docstrings: {total_docstrings} / {total_test_methods} ({docstring_percentage:.1f}%)")
        
        if docstring_percentage < 80:
            self.issues.append(
                f"⚠️  Only {docstring_percentage:.0f}% of tests have docstrings - should aim for 100%"
            )
        
        # Top test files by size
        print("\n📦 LARGEST TEST FILES")
        print("-" * 80)
        sorted_by_methods = sorted(analyses, key=lambda a: a['test_methods'], reverse=True)[:10]
        for a in sorted_by_methods[:5]:
            print(f"  {a['path'].name}: {a['test_methods']} tests, {a['lines']} lines")
        
        # Issues and recommendations
        print("\n🔍 ISSUES FOUND")
        print("-" * 80)
        if self.issues:
            for issue in self.issues:
                print(issue)
        else:
            print("✅ No major issues found!")
        
        # Recommendations
        print("\n💡 RECOMMENDATIONS")
        print("-" * 80)
        
        if total_breakpoints > 0:
            print("1. Remove all breakpoints:")
            print("   python remove_breakpoints.py")
        
        if marker_count == 0:
            print("2. Add pytest markers to categorize tests:")
            print("   @pytest.mark.flop, @pytest.mark.nut_hands, etc.")
        
        if docstring_percentage < 100:
            print("3. Add docstrings to all tests explaining the scenario")
        
        print("4. Set up pytest.ini configuration file")
        print("5. Create conftest.py with shared fixtures")
        print("6. Refactor tests to use helper functions from test_utils.py")
        print("7. Set up CI/CD to run tests automatically")
        
        print("\n" + "=" * 80)


def main():
    test_dirs = ['test_new_bot_run (atm)', 'test_old_bot_run (atm)']
    
    analyzer = TestAnalyzer(test_dirs)
    analyzer.find_test_files()
    
    if not analyzer.test_files:
        print("No test files found!")
        return 1
    
    analyses = analyzer.analyze_all()
    analyzer.generate_report(analyses)
    
    return 0


if __name__ == '__main__':
    import sys
    sys.exit(main())
