"""
Contributor Intelligence Engine
Identifies top contributors, contribution imbalance, bus factor, and ownership risks.
"""

from typing import Dict, Any, List, Tuple


class ContributorIntelligence:
    """Analyzes contributor patterns and risks."""

    def analyze_contributors(self, repo_data: Dict[str, Any]) -> Dict[str, Any]:
        """
        Analyze contributor patterns and identify risks.
        
        Args:
            repo_data: Repository data including commit history
            
        Returns:
            Contributor analysis with risk assessment
        """
        contributors = repo_data.get("contributors", [])
        
        return {
            "total_contributors": len(contributors),
            "top_contributors": self._get_top_contributors(contributors),
            "contribution_imbalance": self._calculate_imbalance(contributors),
            "bus_factor": self._calculate_bus_factor(contributors),
            "ownership_risk": self._assess_ownership_risk(contributors),
            "active_contributors": self._count_active_contributors(contributors)
        }

    def _get_top_contributors(self, contributors: List[Dict]) -> List[Dict]:
        """Get top 5 contributors by commit count."""
        sorted_contributors = sorted(
            contributors,
            key=lambda x: x.get("commits", 0),
            reverse=True
        )[:5]
        
        return [
            {
                "name": c.get("name"),
                "commits": c.get("commits", 0),
                "percentage": f"{(c.get('commits', 0) / sum(x.get('commits', 0) for x in contributors) * 100):.1f}%" if contributors else "0%"
            }
            for c in sorted_contributors
        ]

    def _calculate_imbalance(self, contributors: List[Dict]) -> Dict[str, Any]:
        """Calculate contribution imbalance metrics."""
        if not contributors:
            return {"ratio": 0, "assessment": "No contributors"}
        
        total_commits = sum(c.get("commits", 0) for c in contributors)
        top_commits = contributors[0].get("commits", 0) if contributors else 0
        
        ratio = (top_commits / total_commits * 100) if total_commits > 0 else 0
        
        return {
            "top_contributor_percentage": f"{ratio:.1f}%",
            "risk_level": self._assess_concentration_risk(ratio)
        }

    def _calculate_bus_factor(self, contributors: List[Dict]) -> Dict[str, Any]:
        """
        Calculate bus factor (how many contributors would need to leave to break the project).
        """
        if not contributors:
            return {"bus_factor": 0, "risk": "Critical"}
        
        total_commits = sum(c.get("commits", 0) for c in contributors)
        cumulative = 0
        bus_factor = 0
        
        for contributor in sorted(contributors, key=lambda x: x.get("commits", 0), reverse=True):
            cumulative += contributor.get("commits", 0)
            bus_factor += 1
            if cumulative >= total_commits * 0.5:  # 50% of commits
                break
        
        return {
            "bus_factor": bus_factor,
            "risk": self._assess_bus_factor_risk(bus_factor, len(contributors))
        }

    def _assess_ownership_risk(self, contributors: List[Dict]) -> Dict[str, Any]:
        """Assess risk of project ownership concentration."""
        if not contributors:
            return {"risk_level": "Critical", "reason": "No contributors"}
        
        top_5_commits = sum(c.get("commits", 0) for c in sorted(contributors, key=lambda x: x.get("commits", 0), reverse=True)[:5])
        total_commits = sum(c.get("commits", 0) for c in contributors)
        
        top_5_percentage = (top_5_commits / total_commits * 100) if total_commits > 0 else 0
        
        if top_5_percentage > 80:
            return {"risk_level": "High", "reason": "Top 5 contributors control >80% of codebase"}
        elif top_5_percentage > 60:
            return {"risk_level": "Medium", "reason": "Top 5 contributors control 60-80% of codebase"}
        else:
            return {"risk_level": "Low", "reason": "Healthy contribution distribution"}

    def _count_active_contributors(self, contributors: List[Dict]) -> int:
        """Count contributors with commits in last 6 months."""
        from datetime import datetime, timedelta
        cutoff = datetime.now() - timedelta(days=180)
        
        active = 0
        for c in contributors:
            last_commit = c.get("last_commit_date")
            if last_commit:
                try:
                    if isinstance(last_commit, str):
                        last_commit = datetime.fromisoformat(last_commit.replace('Z', '+00:00'))
                    if last_commit > cutoff:
                        active += 1
                except:
                    pass
        
        return active

    def _assess_concentration_risk(self, percentage: float) -> str:
        """Assess risk level based on concentration percentage."""
        if percentage > 50:
            return "High"
        elif percentage > 30:
            return "Medium"
        else:
            return "Low"

    def _assess_bus_factor_risk(self, bus_factor: int, total: int) -> str:
        """Assess risk based on bus factor."""
        ratio = bus_factor / total if total > 0 else 0
        
        if ratio > 0.5:
            return "Critical"
        elif ratio > 0.3:
            return "High"
        elif ratio > 0.1:
            return "Medium"
        else:
            return "Low"
