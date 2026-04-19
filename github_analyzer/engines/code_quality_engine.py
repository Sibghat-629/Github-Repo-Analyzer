"""
Code Quality Engine
Detects complexity issues, poor structure, and missing tests.
"""

from typing import Dict, Any, List


class CodeQualityEngine:
    """Analyzes code quality metrics."""

    def analyze_code_quality(self, repo_data: Dict[str, Any]) -> Dict[str, Any]:
        """
        Analyze code quality.
        
        Args:
            repo_data: Repository data and code samples
            
        Returns:
            Code quality analysis
        """
        code_samples = repo_data.get("code_samples", {})
        files = repo_data.get("files", [])
        
        return {
            "complexity_analysis": self._analyze_complexity(code_samples),
            "structure_assessment": self._assess_structure(files),
            "test_coverage": self._assess_test_coverage(files),
            "quality_score": self._calculate_quality_score(code_samples, files),
            "refactoring_suggestions": self._generate_refactoring_suggestions(code_samples, files)
        }

    def _analyze_complexity(self, code_samples: Dict[str, str]) -> Dict[str, Any]:
        """Analyze code complexity."""
        issues = []
        
        for filename, content in code_samples.items():
            lines = content.split('\n')
            
            # Check for very long functions
            in_function = False
            function_lines = 0
            
            for line in lines:
                if any(x in line for x in ["def ", "function ", "public ", "private "]):
                    in_function = True
                    function_lines = 0
                elif in_function and line.strip() == "":
                    if function_lines > 50:
                        issues.append({
                            "file": filename,
                            "issue": f"Long function ({function_lines} lines)",
                            "severity": "Medium",
                            "suggestion": "Break into smaller, single-responsibility functions"
                        })
                    in_function = False
                else:
                    if in_function:
                        function_lines += 1
            
            # Check for deeply nested code
            for i, line in enumerate(lines):
                indent = len(line) - len(line.lstrip())
                if indent > 24:  # More than 6 levels of nesting
                    issues.append({
                        "file": filename,
                        "line": i + 1,
                        "issue": "Deep nesting (>6 levels)",
                        "severity": "Low",
                        "suggestion": "Extract logic to separate functions"
                    })
                    break
        
        return {
            "complexity_issues": issues[:5],
            "overall_complexity": "Medium" if len(issues) > 5 else "Low"
        }

    def _assess_structure(self, files: List[str]) -> Dict[str, Any]:
        """Assess code structure."""
        issues = []
        
        # Check for consistent naming
        snake_case = sum(1 for f in files if f.count(".") > 0 if "_" in f.split(".")[-2])
        camel_case = sum(1 for f in files if f.count(".") > 0 if any(c.isupper() for c in f.split(".")[-2]))
        
        if snake_case > 0 and camel_case > 0:
            issues.append({
                "issue": "Inconsistent naming convention",
                "suggestion": "Use consistent naming (either snake_case or camelCase)"
            })
        
        # Check for proper separation
        has_src = any("src" in f for f in files)
        has_test = any("test" in f.lower() for f in files)
        
        return {
            "structure_issues": issues,
            "has_organized_source": has_src,
            "has_tests": has_test,
            "structure_quality": "Good" if has_src and has_test else "Fair"
        }

    def _assess_test_coverage(self, files: List[str]) -> Dict[str, Any]:
        """Assess test coverage."""
        test_files = [f for f in files if "test" in f.lower()]
        total_files = len(files)
        
        coverage_ratio = len(test_files) / total_files if total_files > 0 else 0
        
        return {
            "test_files": len(test_files),
            "estimated_coverage": f"{coverage_ratio * 100:.1f}%",
            "has_unit_tests": any("unit" in f.lower() for f in test_files),
            "has_integration_tests": any("integration" in f.lower() for f in test_files),
            "coverage_assessment": self._coverage_assessment(coverage_ratio)
        }

    def _calculate_quality_score(self, code_samples: Dict, files: List[str]) -> int:
        """Calculate overall code quality score (0-100)."""
        score = 60  # Base score
        
        # Complexity
        if len(code_samples) == 0:
            score -= 10
        
        # Tests
        test_files = len([f for f in files if "test" in f.lower()])
        if test_files > len(files) * 0.3:
            score += 15
        elif test_files > 0:
            score += 8
        
        # Documentation
        has_readme = any("readme" in f.lower() for f in files)
        if has_readme:
            score += 10
        
        # Structure
        has_src = any("src" in f for f in files)
        if has_src:
            score += 10
        
        return min(score, 100)

    def _generate_refactoring_suggestions(self, code_samples: Dict, files: List[str]) -> List[str]:
        """Generate refactoring suggestions."""
        suggestions = []
        
        # Test coverage
        test_ratio = len([f for f in files if "test" in f.lower()]) / len(files) if files else 0
        if test_ratio < 0.2:
            suggestions.append("Increase test coverage - aim for >80% code coverage")
        
        # Documentation
        if not any("readme" in f.lower() for f in files):
            suggestions.append("Add comprehensive README.md documentation")
        
        # Code comments
        total_lines = sum(len(content.split('\n')) for content in code_samples.values())
        comment_lines = sum(content.count('#') for content in code_samples.values())
        if comment_lines < total_lines * 0.1:
            suggestions.append("Add more inline documentation and comments")
        
        # Error handling
        if not any("try" in code for code in code_samples.values()):
            suggestions.append("Implement proper error handling and validation")
        
        suggestions.append("Use linting tools (ESLint, Pylint) to enforce code standards")
        
        return suggestions[:5]

    def _coverage_assessment(self, ratio: float) -> str:
        """Assess test coverage ratio."""
        if ratio >= 0.8:
            return "Excellent"
        elif ratio >= 0.5:
            return "Good"
        elif ratio >= 0.2:
            return "Fair"
        else:
            return "Poor"
