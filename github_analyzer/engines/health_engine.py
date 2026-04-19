"""
Repository Health Engine
Evaluates repository health based on commit frequency, PR merge rate, issue resolution time, and release consistency.
"""

from datetime import datetime, timedelta
from typing import Dict, Any, List


class RepositoryHealthEngine:
    """Analyzes and scores repository health."""

    def __init__(self):
        self.health_score = 0
        self.analysis = {}

    def calculate_health_score(self, repo_data: Dict[str, Any]) -> Dict[str, Any]:
        """
        Calculate overall health score (0-100) based on multiple factors.
        
        Args:
            repo_data: Repository metadata and statistics
            
        Returns:
            Dictionary with health score and detailed breakdown
        """
        factors = {}
        
        # Commit frequency (25%)
        commit_score = self._evaluate_commit_frequency(repo_data.get("commits", []))
        factors["commit_frequency"] = {"score": commit_score, "weight": 25}
        
        # PR merge rate (20%)
        pr_score = self._evaluate_pr_metrics(repo_data.get("pull_requests", []))
        factors["pr_health"] = {"score": pr_score, "weight": 20}
        
        # Issue resolution time (20%)
        issue_score = self._evaluate_issue_resolution(repo_data.get("issues", []))
        factors["issue_resolution"] = {"score": issue_score, "weight": 20}
        
        # Release consistency (15%)
        release_score = self._evaluate_release_consistency(repo_data.get("releases", []))
        factors["release_consistency"] = {"score": release_score, "weight": 15}
        
        # Maintenance activity (20%)
        maintenance_score = self._evaluate_maintenance(repo_data)
        factors["maintenance"] = {"score": maintenance_score, "weight": 20}
        
        # Calculate weighted average
        total_weight = sum(f["weight"] for f in factors.values())
        weighted_sum = sum((f["score"] * f["weight"]) for f in factors.values())
        self.health_score = int(weighted_sum / total_weight) if total_weight > 0 else 0
        
        return {
            "health_score": self.health_score,
            "max_score": 100,
            "factors": factors,
            "reasoning": self._generate_health_reasoning()
        }

    def _evaluate_commit_frequency(self, commits: List[Dict]) -> int:
        """Evaluate commit frequency health."""
        if not commits:
            return 0
        
        # Expected: commits per month
        recent_commits = [c for c in commits if self._is_recent(c.get("date"))]
        
        if len(recent_commits) >= 20:
            return 100  # Excellent
        elif len(recent_commits) >= 10:
            return 75   # Good
        elif len(recent_commits) >= 5:
            return 50   # Fair
        else:
            return 25   # Poor

    def _evaluate_pr_metrics(self, prs: List[Dict]) -> int:
        """Evaluate PR merge rate and review quality."""
        if not prs:
            return 60
        
        merged = len([p for p in prs if p.get("merged", False)])
        merge_rate = (merged / len(prs)) * 100 if prs else 0
        
        if merge_rate >= 80:
            return 100
        elif merge_rate >= 60:
            return 75
        elif merge_rate >= 40:
            return 50
        else:
            return 25

    def _evaluate_issue_resolution(self, issues: List[Dict]) -> int:
        """Evaluate issue resolution time and closure rate."""
        if not issues:
            return 60
        
        closed = len([i for i in issues if i.get("closed", False)])
        closure_rate = (closed / len(issues)) * 100 if issues else 0
        
        if closure_rate >= 80:
            return 100
        elif closure_rate >= 60:
            return 75
        elif closure_rate >= 40:
            return 50
        else:
            return 25

    def _evaluate_release_consistency(self, releases: List[Dict]) -> int:
        """Evaluate release frequency and consistency."""
        if not releases or len(releases) < 2:
            return 40
        
        # Check if releases are regular
        recent_releases = [r for r in releases if self._is_recent(r.get("date"), months=6)]
        
        if len(recent_releases) >= 4:
            return 100  # One per month
        elif len(recent_releases) >= 2:
            return 75
        elif len(recent_releases) >= 1:
            return 50
        else:
            return 25

    def _evaluate_maintenance(self, repo_data: Dict) -> int:
        """Evaluate ongoing maintenance activity."""
        indicators = 0
        max_indicators = 5
        
        if repo_data.get("last_commit_recent"):
            indicators += 1
        if repo_data.get("dependencies_updated"):
            indicators += 1
        if repo_data.get("security_patches_applied"):
            indicators += 1
        if repo_data.get("documentation_updated"):
            indicators += 1
        if repo_data.get("ci_cd_active"):
            indicators += 1
        
        return int((indicators / max_indicators) * 100)

    def _is_recent(self, date: Any, months: int = 3) -> bool:
        """Check if a date is recent (within specified months)."""
        if not date:
            return False
        try:
            if isinstance(date, str):
                date = datetime.fromisoformat(date.replace('Z', '+00:00'))
            cutoff = datetime.now(date.tzinfo) - timedelta(days=30*months)
            return date > cutoff
        except:
            return False

    def _generate_health_reasoning(self) -> str:
        """Generate reasoning for the health score."""
        if self.health_score >= 80:
            return "Excellent health: Active development, good maintenance, consistent releases"
        elif self.health_score >= 60:
            return "Good health: Regular activity and maintenance, some areas for improvement"
        elif self.health_score >= 40:
            return "Fair health: Moderate activity but inconsistent maintenance patterns"
        else:
            return "Poor health: Low activity, inconsistent maintenance, or stale codebase"
