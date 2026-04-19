"""
Security Analysis Engine
Detects vulnerable dependencies, exposed secrets, and insecure practices.
"""

from typing import Dict, Any, List


class SecurityAnalysis:
    """Analyzes security risks and vulnerabilities."""

    # Known vulnerable package patterns
    VULNERABLE_PATTERNS = {
        "high": ["eval", "exec", "pickle", "yaml.load", "jwt"],
        "medium": ["crypto", "hash", "password", "token"],
        "low": ["log", "debug"],
    }

    # Secret patterns to detect
    SECRET_PATTERNS = {
        "api_keys": [r"api[_-]?key", r"apikey"],
        "tokens": [r"token", r"auth[_-]?token"],
        "passwords": [r"password", r"passwd", r"pwd"],
        "credentials": [r"secret", r"credential"],
        "database": [r"db[_-]?url", r"database[_-]?url", r"mongodb.*:/"],
    }

    def analyze_security(self, repo_data: Dict[str, Any]) -> Dict[str, Any]:
        """
        Analyze security risks.
        
        Args:
            repo_data: Repository data
            
        Returns:
            Security analysis with risk assessment
        """
        dependencies = repo_data.get("dependencies", {})
        files = repo_data.get("files", [])
        code_samples = repo_data.get("code_samples", {})
        
        return {
            "vulnerable_dependencies": self._check_vulnerable_deps(dependencies),
            "exposed_secrets": self._check_for_secrets(code_samples),
            "insecure_practices": self._check_insecure_practices(code_samples),
            "risk_classification": self._classify_risk(dependencies, code_samples),
            "recommendations": self._generate_security_recommendations(dependencies)
        }

    def _check_vulnerable_deps(self, dependencies: Dict[str, str]) -> List[Dict[str, Any]]:
        """Check for known vulnerable dependencies."""
        vulnerable = []
        
        # Common vulnerable packages (simplified check)
        known_vulnerable = {
            "lodash": "4.17.0",  # Some versions have vulnerabilities
            "moment": "2.20.0",
            "uglify-js": "3.0.0",
        }
        
        for dep, version in dependencies.items():
            if dep.lower() in known_vulnerable:
                vulnerable.append({
                    "package": dep,
                    "version": version,
                    "risk": "Medium",
                    "recommendation": f"Update {dep} to latest stable version"
                })
        
        return vulnerable

    def _check_for_secrets(self, code_samples: Dict[str, str]) -> List[Dict[str, Any]]:
        """Check for exposed secrets in code."""
        exposed = []
        
        for filename, content in code_samples.items():
            # Simple pattern matching for secrets
            if any(x in content.lower() for x in ["password=", "api_key=", "secret=", "token="]):
                if not any(x in content for x in ["example", "test", "demo"]):
                    exposed.append({
                        "file": filename,
                        "type": "Potential secret exposure",
                        "risk": "High",
                        "recommendation": "Remove secret from code and use environment variables"
                    })
        
        return exposed

    def _check_insecure_practices(self, code_samples: Dict[str, str]) -> List[Dict[str, Any]]:
        """Check for insecure coding practices."""
        issues = []
        
        for filename, content in code_samples.items():
            # Check for eval usage
            if "eval(" in content:
                issues.append({
                    "file": filename,
                    "issue": "Use of eval() function",
                    "risk": "High",
                    "recommendation": "Avoid eval() - use safer alternatives"
                })
            
            # Check for unvalidated input
            if any(x in content for x in ["user_input", "request.body", "request.query"]):
                if "validate" not in content.lower():
                    issues.append({
                        "file": filename,
                        "issue": "Unvalidated user input",
                        "risk": "Medium",
                        "recommendation": "Implement input validation and sanitization"
                    })
            
            # Check for hardcoded URLs
            if "http://" in content and not any(x in content for x in ["example.com", "localhost", "127.0.0.1"]):
                issues.append({
                    "file": filename,
                    "issue": "Hardcoded URLs",
                    "risk": "Medium",
                    "recommendation": "Move URLs to configuration files"
                })
        
        return issues

    def _classify_risk(self, dependencies: Dict, code_samples: Dict) -> Dict[str, Any]:
        """Classify overall security risk level."""
        risk_score = 0
        factors = []
        
        # Check dependencies
        if len(dependencies) > 100:
            risk_score += 10
            factors.append("High dependency count increases attack surface")
        
        # Check for outdated patterns
        content = " ".join(code_samples.values()).lower()
        if "http://" in content and "https://" not in content:
            risk_score += 15
            factors.append("Unencrypted communication detected")
        
        # Classify
        if risk_score >= 30:
            return {"level": "High", "score": min(risk_score, 100), "factors": factors}
        elif risk_score >= 15:
            return {"level": "Medium", "score": min(risk_score, 100), "factors": factors}
        else:
            return {"level": "Low", "score": min(risk_score, 100), "factors": factors}

    def _generate_security_recommendations(self, dependencies: Dict) -> List[str]:
        """Generate security recommendations."""
        recommendations = [
            "Enable dependabot for automated dependency updates",
            "Implement security scanning in CI/CD pipeline",
            "Regular security audits of dependencies",
            "Use environment variables for sensitive configuration",
            "Implement rate limiting and input validation",
            "Enable HTTPS/TLS for all communications",
            "Regular security training for development team",
        ]
        return recommendations[:5]  # Top 5
