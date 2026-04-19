"""
Activity & Trend Analysis Engine
Identifies growth/decline trends, maintenance consistency, and community engagement.
"""

from typing import Dict, Any, List
from datetime import datetime, timedelta


class ActivityTrendAnalysis:
    """Analyzes repository activity trends."""

    def analyze_trends(self, repo_data: Dict[str, Any]) -> Dict[str, Any]:
        """
        Analyze activity trends.
        
        Args:
            repo_data: Repository data including commit history
            
        Returns:
            Trend analysis
        """
        commits = repo_data.get("commits", [])
        prs = repo_data.get("pull_requests", [])
        issues = repo_data.get("issues", [])
        
        return {
            "commit_trends": self._analyze_commit_trends(commits),
            "pr_trends": self._analyze_pr_trends(prs),
            "issue_trends": self._analyze_issue_trends(issues),
            "community_engagement": self._measure_engagement(commits, prs, issues),
            "overall_trend": self._classify_trend(commits, prs, issues)
        }

    def _analyze_commit_trends(self, commits: List[Dict]) -> Dict[str, Any]:
        """Analyze commit frequency trends."""
        if not commits:
            return {
                "trend": "No data",
                "weekly_average": 0,
                "recent_activity": "Stale"
            }
        
        now = datetime.now()
        
        # Commits in last week, month, and 3 months
        week_ago = now - timedelta(days=7)
        month_ago = now - timedelta(days=30)
        three_months_ago = now - timedelta(days=90)
        
        last_week = len([c for c in commits if self._parse_date(c.get("date")) > week_ago])
        last_month = len([c for c in commits if self._parse_date(c.get("date")) > month_ago])
        last_3_months = len([c for c in commits if self._parse_date(c.get("date")) > three_months_ago])
        
        # Trend direction
        if last_week > last_month / 4.3:
            trend = "Growing"
        elif last_week > 0:
            trend = "Stable"
        elif last_month > 0:
            trend = "Declining"
        else:
            trend = "Stale"
        
        return {
            "trend": trend,
            "commits_last_week": last_week,
            "commits_last_month": last_month,
            "commits_last_3_months": last_3_months,
            "weekly_average": round(last_month / 4.3, 2)
        }

    def _analyze_pr_trends(self, prs: List[Dict]) -> Dict[str, Any]:
        """Analyze pull request trends."""
        if not prs:
            return {
                "average_merge_time": "N/A",
                "pr_velocity": "No data",
                "open_prs": 0
            }
        
        open_prs = len([p for p in prs if not p.get("merged", False)])
        merged_prs = len([p for p in prs if p.get("merged", False)])
        
        merge_rate = (merged_prs / len(prs) * 100) if prs else 0
        
        return {
            "total_prs": len(prs),
            "open_prs": open_prs,
            "merged_prs": merged_prs,
            "merge_rate": f"{merge_rate:.1f}%",
            "pr_velocity": self._classify_pr_velocity(merged_prs)
        }

    def _analyze_issue_trends(self, issues: List[Dict]) -> Dict[str, Any]:
        """Analyze issue trends."""
        if not issues:
            return {
                "total_issues": 0,
                "open_issues": 0,
                "resolution_trend": "No data"
            }
        
        open_issues = len([i for i in issues if not i.get("closed", False)])
        closed_issues = len([i for i in issues if i.get("closed", False)])
        
        closure_rate = (closed_issues / len(issues) * 100) if issues else 0
        
        return {
            "total_issues": len(issues),
            "open_issues": open_issues,
            "closed_issues": closed_issues,
            "closure_rate": f"{closure_rate:.1f}%",
            "resolution_health": self._classify_resolution_health(closure_rate)
        }

    def _measure_engagement(self, commits: List[Dict], prs: List[Dict], issues: List[Dict]) -> Dict[str, Any]:
        """Measure community engagement."""
        now = datetime.now()
        month_ago = now - timedelta(days=30)
        
        recent_commits = len([c for c in commits if self._parse_date(c.get("date")) > month_ago])
        recent_prs = len([p for p in prs if self._parse_date(p.get("date")) > month_ago])
        recent_issues = len([i for i in issues if self._parse_date(i.get("date")) > month_ago])
        
        total_activity = recent_commits + recent_prs + recent_issues
        
        return {
            "recent_commits": recent_commits,
            "recent_prs": recent_prs,
            "recent_issues": recent_issues,
            "total_activity_last_30_days": total_activity,
            "engagement_level": self._classify_engagement(total_activity)
        }

    def _classify_trend(self, commits: List[Dict], prs: List[Dict], issues: List[Dict]) -> str:
        """Classify overall project trend."""
        now = datetime.now()
        week_ago = now - timedelta(days=7)
        
        recent_activity = len([c for c in commits if self._parse_date(c.get("date")) > week_ago])
        recent_activity += len([p for p in prs if self._parse_date(p.get("date")) > week_ago])
        
        if recent_activity > 10:
            return "Growing"
        elif recent_activity > 3:
            return "Stable"
        elif recent_activity > 0:
            return "Declining"
        else:
            return "Stale"

    def _parse_date(self, date: Any) -> datetime:
        """Parse date string to datetime."""
        try:
            if isinstance(date, str):
                return datetime.fromisoformat(date.replace('Z', '+00:00'))
            return date if isinstance(date, datetime) else datetime.now()
        except:
            return datetime.now()

    def _classify_pr_velocity(self, merged: int) -> str:
        """Classify PR merge velocity."""
        if merged >= 20:
            return "Very High"
        elif merged >= 10:
            return "High"
        elif merged >= 5:
            return "Moderate"
        else:
            return "Low"

    def _classify_resolution_health(self, closure_rate: float) -> str:
        """Classify issue resolution health."""
        if closure_rate >= 80:
            return "Excellent"
        elif closure_rate >= 60:
            return "Good"
        elif closure_rate >= 40:
            return "Fair"
        else:
            return "Poor"

    def _classify_engagement(self, activity: int) -> str:
        """Classify community engagement level."""
        if activity >= 50:
            return "Very High"
        elif activity >= 20:
            return "High"
        elif activity >= 10:
            return "Moderate"
        else:
            return "Low"
