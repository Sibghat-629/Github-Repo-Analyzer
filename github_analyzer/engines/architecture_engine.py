"""
System Architecture Analysis Engine
Analyzes backend structure, frontend framework, API style, and scalability insights.
"""

from typing import Dict, Any, List


class SystemArchitectureAnalysis:
    """Analyzes system architecture and design patterns."""

    def analyze_architecture(self, repo_data: Dict[str, Any], tech_stack: Dict) -> Dict[str, Any]:
        """
        Analyze system architecture and design.
        
        Args:
            repo_data: Repository data
            tech_stack: Detected tech stack information
            
        Returns:
            Architecture analysis with improvement suggestions
        """
        files = repo_data.get("files", [])
        structure = repo_data.get("directory_structure", {})
        
        return {
            "backend_structure": self._analyze_backend(files, structure),
            "frontend_framework": self._analyze_frontend(tech_stack),
            "api_style": self._detect_api_style(files),
            "scalability_assessment": self._assess_scalability(files, tech_stack),
            "modularity_score": self._assess_modularity(structure),
            "improvement_suggestions": self._generate_improvements(repo_data, tech_stack)
        }

    def _analyze_backend(self, files: List[str], structure: Dict) -> Dict[str, Any]:
        """Analyze backend structure."""
        backend_patterns = {
            "layered": ["controllers", "services", "models", "repositories"],
            "microservices": ["services", "api", "proto", "grpc"],
            "event_driven": ["events", "subscribers", "publishers", "queue"],
            "modular": ["modules", "features", "packages"],
        }
        
        detected_patterns = []
        all_content = " ".join(files).lower()
        
        for pattern_name, keywords in backend_patterns.items():
            if any(kw in all_content for kw in keywords):
                detected_patterns.append(pattern_name)
        
        return {
            "detected_patterns": detected_patterns,
            "structure_type": detected_patterns[0] if detected_patterns else "Unknown"
        }

    def _analyze_frontend(self, tech_stack: Dict) -> Dict[str, Any]:
        """Analyze frontend framework."""
        frameworks = tech_stack.get("frameworks", [])
        
        frontend_frameworks = [f for f in frameworks if f in ["react", "angular", "vue", "svelte", "next"]]
        
        return {
            "framework": frontend_frameworks[0] if frontend_frameworks else "Unknown",
            "frameworks_detected": frontend_frameworks
        }

    def _detect_api_style(self, files: List[str]) -> Dict[str, Any]:
        """Detect API style (REST, GraphQL, etc.)."""
        content = " ".join(files).lower()
        
        api_style = "Unknown"
        confidence = "low"
        
        if any(x in content for x in ["graphql", "apollo", "relay"]):
            api_style = "GraphQL"
            confidence = "high"
        elif any(x in content for x in ["rest", "restful", "openapi", "swagger"]):
            api_style = "REST"
            confidence = "high"
        elif any(x in content for x in ["grpc", "protobuf"]):
            api_style = "gRPC"
            confidence = "high"
        elif any(x in content for x in ["websocket", "socket.io"]):
            api_style = "WebSocket"
            confidence = "medium"
        
        return {
            "style": api_style,
            "confidence": confidence
        }

    def _assess_scalability(self, files: List[str], tech_stack: Dict) -> Dict[str, Any]:
        """Assess scalability potential."""
        content = " ".join(files).lower()
        
        scalability_score = 0
        factors = []
        
        # Check for horizontal scaling indicators
        if any(x in content for x in ["docker", "kubernetes", "container"]):
            scalability_score += 20
            factors.append("Containerization ready")
        
        if any(x in content for x in ["cache", "redis"]):
            scalability_score += 15
            factors.append("Caching layer present")
        
        if any(x in content for x in ["queue", "kafka", "rabbitmq"]):
            scalability_score += 15
            factors.append("Message queue infrastructure")
        
        if any(x in content for x in ["database", "mongodb", "postgresql", "dynamodb"]):
            scalability_score += 10
            factors.append("Database configured")
        
        if "microservices" in str(tech_stack.get("architecture_type", {})):
            scalability_score += 20
            factors.append("Microservices architecture")
        
        return {
            "scalability_score": min(scalability_score, 100),
            "factors": factors,
            "assessment": self._scalability_assessment(scalability_score)
        }

    def _assess_modularity(self, structure: Dict) -> int:
        """Assess code modularity."""
        # Placeholder: would analyze directory depth, separation of concerns
        return 65

    def _generate_improvements(self, repo_data: Dict, tech_stack: Dict) -> List[str]:
        """Generate architecture improvement suggestions."""
        improvements = []
        
        # Analyze current state
        files = repo_data.get("files", [])
        content = " ".join(files).lower()
        
        # Suggest improvements based on gaps
        if "docker" not in content and "kubernetes" not in content:
            improvements.append("Containerize application with Docker for deployment consistency")
        
        if "test" not in content:
            improvements.append("Implement comprehensive test coverage (unit, integration, e2e)")
        
        if "ci" not in content and "github" not in content:
            improvements.append("Set up CI/CD pipeline (GitHub Actions, Jenkins, or GitLab CI)")
        
        if "cache" not in content:
            improvements.append("Implement caching layer (Redis) for performance optimization")
        
        if "microservices" not in str(tech_stack.get("architecture_type")):
            improvements.append("Consider microservices architecture for better scalability")
        
        return improvements[:5]  # Top 5

    def _scalability_assessment(self, score: int) -> str:
        """Generate scalability assessment text."""
        if score >= 80:
            return "Highly scalable architecture with good practices"
        elif score >= 60:
            return "Scalable with some improvements needed"
        elif score >= 40:
            return "Limited scalability - significant improvements recommended"
        else:
            return "Poor scalability - major architectural changes needed"
