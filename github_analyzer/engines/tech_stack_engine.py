"""
Tech Stack Detection Engine
Identifies programming languages, frameworks, libraries, databases, and DevOps tools.
"""

from typing import Dict, Any, List


class TechStackDetection:
    """Analyzes and detects technology stack."""

    # Known patterns for framework/library detection
    FRAMEWORK_PATTERNS = {
        "react": ["react", "jsx", "next", "react-dom"],
        "angular": ["angular", "@angular"],
        "vue": ["vue", "vuex"],
        "express": ["express", "express-js"],
        "django": ["django"],
        "flask": ["flask"],
        "spring": ["spring", "spring-boot"],
        "rails": ["rails", "activerecord"],
        "fastapi": ["fastapi"],
        "asp.net": ["aspnetcore", "microsoft.aspnetcore"],
    }

    DATABASE_PATTERNS = {
        "postgresql": ["postgresql", "postgres", "pg"],
        "mongodb": ["mongodb", "mongo"],
        "mysql": ["mysql", "mariadb"],
        "redis": ["redis"],
        "elasticsearch": ["elasticsearch"],
        "dynamodb": ["dynamodb", "aws-sdk"],
        "firestore": ["firestore", "firebase"],
        "sql-server": ["sql-server", "mssql"],
    }

    DEVOPS_PATTERNS = {
        "docker": ["docker"],
        "kubernetes": ["kubernetes", "k8s"],
        "jenkins": ["jenkins"],
        "github-actions": ["github-actions", ".github/workflows"],
        "gitlab-ci": ["gitlab-ci"],
        "terraform": ["terraform", "hcl"],
        "ansible": ["ansible"],
        "aws": ["boto", "aws-cdk"],
        "gcp": ["google-cloud"],
        "azure": ["azure"],
    }

    def detect_tech_stack(self, repo_data: Dict[str, Any]) -> Dict[str, Any]:
        """
        Detect technology stack from repository data.
        
        Args:
            repo_data: Repository metadata and file listing
            
        Returns:
            Comprehensive tech stack analysis
        """
        files = repo_data.get("files", [])
        dependencies = repo_data.get("dependencies", {})
        readme = repo_data.get("readme", "").lower()
        
        return {
            "languages": self._detect_languages(files),
            "frameworks": self._detect_frameworks(files, dependencies, readme),
            "libraries": self._detect_libraries(dependencies),
            "databases": self._detect_databases(files, dependencies, readme),
            "devops_tools": self._detect_devops_tools(files, dependencies),
            "architecture_type": self._infer_architecture(files, dependencies),
            "primary_language": self._get_primary_language(files),
        }

    def _detect_languages(self, files: List[str]) -> List[Dict[str, Any]]:
        """Detect programming languages used."""
        language_map = {
            ".js": "JavaScript",
            ".ts": "TypeScript",
            ".py": "Python",
            ".java": "Java",
            ".go": "Go",
            ".rs": "Rust",
            ".cpp": "C++",
            ".c": "C",
            ".cs": "C#",
            ".php": "PHP",
            ".rb": "Ruby",
            ".swift": "Swift",
            ".kt": "Kotlin",
        }
        
        languages = {}
        for file in files:
            for ext, lang in language_map.items():
                if file.endswith(ext):
                    languages[lang] = languages.get(lang, 0) + 1
        
        return [
            {"language": lang, "file_count": count}
            for lang, count in sorted(languages.items(), key=lambda x: x[1], reverse=True)
        ]

    def _detect_frameworks(self, files: List[str], deps: Dict, readme: str) -> List[str]:
        """Detect web frameworks."""
        frameworks = set()
        all_content = " ".join(files + list(deps.keys()) + [readme]).lower()
        
        for framework, patterns in self.FRAMEWORK_PATTERNS.items():
            if any(pattern in all_content for pattern in patterns):
                frameworks.add(framework)
        
        return sorted(list(frameworks))

    def _detect_libraries(self, dependencies: Dict) -> List[Dict[str, str]]:
        """Extract libraries from dependency files."""
        libraries = []
        
        for lib, version in sorted(dependencies.items())[:20]:  # Top 20
            libraries.append({
                "name": lib,
                "version": version
            })
        
        return libraries

    def _detect_databases(self, files: List[str], deps: Dict, readme: str) -> List[str]:
        """Detect databases."""
        databases = set()
        all_content = " ".join(files + list(deps.keys()) + [readme]).lower()
        
        for db, patterns in self.DATABASE_PATTERNS.items():
            if any(pattern in all_content for pattern in patterns):
                databases.add(db)
        
        return sorted(list(databases))

    def _detect_devops_tools(self, files: List[str], deps: Dict) -> List[str]:
        """Detect DevOps and CI/CD tools."""
        tools = set()
        all_content = " ".join(files + list(deps.keys())).lower()
        
        for tool, patterns in self.DEVOPS_PATTERNS.items():
            if any(pattern in all_content for pattern in patterns):
                tools.add(tool)
        
        return sorted(list(tools))

    def _infer_architecture(self, files: List[str], deps: Dict) -> Dict[str, Any]:
        """Infer architecture type (monolith/microservices/serverless)."""
        content = " ".join(files + list(deps.keys())).lower()
        
        if any(x in content for x in ["serverless", "lambda", "cloud-functions", "aws-lambda"]):
            return {"type": "serverless", "confidence": "high"}
        elif any(x in content for x in ["kubernetes", "k8s", "docker-compose", "swarm"]):
            return {"type": "microservices", "confidence": "high"}
        elif any(x in content for x in ["docker", "container"]):
            return {"type": "microservices", "confidence": "medium"}
        else:
            return {"type": "monolith", "confidence": "medium"}

    def _get_primary_language(self, files: List[str]) -> str:
        """Get primary programming language."""
        languages = self._detect_languages(files)
        try:
            return languages[0]["language"] if languages else "Unknown"
        except (IndexError, KeyError):
            return "Unknown"
