"""
Data Collector Module
Gathers repository data from various sources and prepares it for analysis.
"""

import json
from typing import Dict, Any, List, Optional


class DataCollector:
    """Collects and normalizes repository data."""

    def __init__(self):
        self.repo_data = {}

    def collect_from_github_api(self, repo_url: str) -> Dict[str, Any]:
        """
        Simulate collecting data from GitHub API.
        In production, would use PyGithub or requests library.
        
        Args:
            repo_url: GitHub repository URL
            
        Returns:
            Normalized repository data
        """
        # This is a placeholder that would be replaced with actual API calls
        return {
            "url": repo_url,
            "commits": [],
            "pull_requests": [],
            "issues": [],
            "contributors": [],
            "releases": [],
            "files": [],
            "dependencies": {},
            "readme": ""
        }

    def collect_from_local_repo(self, repo_path: str) -> Dict[str, Any]:
        """
        Collect data from local repository.
        
        Args:
            repo_path: Path to local repository
            
        Returns:
            Repository data
        """
        repo_data = {
            "path": repo_path,
            "commits": [],
            "files": [],
            "dependencies": {},
            "code_samples": {}
        }
        
        try:
            # This would scan the local repository
            import os
            for root, dirs, files in os.walk(repo_path):
                for file in files:
                    repo_data["files"].append(os.path.join(root, file))
        except Exception as e:
            print(f"Error collecting from local repo: {e}")
        
        return repo_data

    def normalize_data(self, raw_data: Dict[str, Any]) -> Dict[str, Any]:
        """
        Normalize raw data to standard format.
        
        Args:
            raw_data: Raw repository data
            
        Returns:
            Normalized data
        """
        normalized = {
            "commits": self._normalize_commits(raw_data.get("commits", [])),
            "pull_requests": self._normalize_prs(raw_data.get("pull_requests", [])),
            "issues": self._normalize_issues(raw_data.get("issues", [])),
            "contributors": self._normalize_contributors(raw_data.get("contributors", [])),
            "releases": self._normalize_releases(raw_data.get("releases", [])),
            "files": self._normalize_files(raw_data.get("files", [])),
            "dependencies": raw_data.get("dependencies", {}),
            "readme": raw_data.get("readme", ""),
            "code_samples": raw_data.get("code_samples", {})
        }
        
        return normalized

    def _normalize_commits(self, commits: List[Any]) -> List[Dict]:
        """Normalize commit data."""
        return [
            {
                "hash": c.get("hash") or c.get("sha"),
                "message": c.get("message"),
                "author": c.get("author"),
                "date": c.get("date"),
                "files_changed": c.get("files_changed", 0)
            }
            for c in commits
        ]

    def _normalize_prs(self, prs: List[Any]) -> List[Dict]:
        """Normalize pull request data."""
        return [
            {
                "id": p.get("id") or p.get("number"),
                "title": p.get("title"),
                "merged": p.get("merged", False),
                "date": p.get("date") or p.get("created_at"),
                "author": p.get("author") or p.get("user"),
                "review_comments": p.get("review_comments", 0)
            }
            for p in prs
        ]

    def _normalize_issues(self, issues: List[Any]) -> List[Dict]:
        """Normalize issue data."""
        return [
            {
                "id": i.get("id") or i.get("number"),
                "title": i.get("title"),
                "closed": i.get("closed", False),
                "date": i.get("date") or i.get("created_at"),
                "labels": i.get("labels", [])
            }
            for i in issues
        ]

    def _normalize_contributors(self, contributors: List[Any]) -> List[Dict]:
        """Normalize contributor data."""
        return [
            {
                "name": c.get("name") or c.get("login"),
                "commits": c.get("commits", 0),
                "last_commit_date": c.get("last_commit_date")
            }
            for c in contributors
        ]

    def _normalize_releases(self, releases: List[Any]) -> List[Dict]:
        """Normalize release data."""
        return [
            {
                "tag": r.get("tag_name") or r.get("tag"),
                "name": r.get("name"),
                "date": r.get("published_at") or r.get("date"),
                "prerelease": r.get("prerelease", False)
            }
            for r in releases
        ]

    def _normalize_files(self, files: List[Any]) -> List[str]:
        """Normalize file listing."""
        result = []
        for f in files:
            if isinstance(f, str):
                result.append(f)
            elif isinstance(f, dict):
                result.append(f.get("path", f.get("name", "")))
        return result

    def load_from_json(self, filepath: str) -> Dict[str, Any]:
        """Load repository data from JSON file."""
        try:
            with open(filepath, 'r') as f:
                return json.load(f)
        except Exception as e:
            print(f"Error loading JSON: {e}")
            return {}

    def save_to_json(self, data: Dict[str, Any], filepath: str) -> None:
        """Save repository data to JSON file."""
        try:
            with open(filepath, 'w') as f:
                json.dump(data, f, indent=2, default=str)
        except Exception as e:
            print(f"Error saving JSON: {e}")
