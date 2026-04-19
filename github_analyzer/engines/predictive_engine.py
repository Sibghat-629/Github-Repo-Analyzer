"""
Predictive Engine
Predicts future activity, project sustainability, and risk of abandonment.
"""

from typing import Dict, Any, List
from datetime import datetime, timedelta


class PredictiveEngine:
    """Predicts project future trajectory."""

    def predict_future(self, repo_data: Dict[str, Any], analysis_results: Dict) -> Dict[str, Any]:
        """
        Predict future project activity and sustainability.
        
        Args:
            repo_data: Repository data
            analysis_results: Results from other analysis engines
            
        Returns:
            Predictive analysis
        """
        commits = repo_data.get("commits", [])
        contributors = repo_data.get("contributors", [])
        
        return {
            "activity_prediction": self._predict_activity(commits),
            "sustainability_score": self._calculate_sustainability(analysis_results),
            "abandonment_risk": self._assess_abandonment_risk(repo_data, analysis_results),
            "growth_projection": self._project_growth(commits, contributors),
            "reasoning": self._generate_reasoning(repo_data, analysis_results)
        }

    def _predict_activity(self, commits: List[Dict]) -> Dict[str, Any]:
        """Predict future activity levels."""
        if not commits:
            return {
                "prediction": "Stale - No recent activity",
                "confidence": "High",
                "reasoning": "No commits found"
            }
        
        # Analyze recent trend
        now = datetime.now()
        week_ago = now - timedelta(days=7)
        month_ago = now - timedelta(days=30)
        
        recent_week = len([c for c in commits if self._parse_date(c.get("date")) > week_ago])
        recent_month = len([c for c in commits if self._parse_date(c.get("date")) > month_ago])
        
        if recent_week > 10:
            prediction = "Expected to remain active"
            confidence = "High"
        elif recent_month > 10:
            prediction = "Activity may decline if trend continues"
            confidence = "Medium"
        elif recent_month > 0:
            prediction = "Project shows signs of slowing down"
            confidence = "Medium"
        else:
            prediction = "High risk of project abandonment"
            confidence = "High"
        
        return {
            "prediction": prediction,
            "confidence": confidence,
            "recent_velocity": recent_month
        }

    def _calculate_sustainability(self, analysis_results: Dict) -> Dict[str, Any]:
        """Calculate project sustainability score."""
        score = 0
        max_score = 100
        factors = []
        
        # Health score (40%)
        health = analysis_results.get("health_score", {}).get("health_score", 0)
        score += (health / 100) * 40
        if health >= 70:
            factors.append("Strong repository health")
        
        # Active contributors (30%)
        active_contributors = analysis_results.get("contributors", {}).get("active_contributors", 0)
        contributor_score = min(active_contributors * 5, 30)
        score += contributor_score
        if active_contributors >= 5:
            factors.append("Healthy contributor base")
        
        # Code quality (20%)
        quality = analysis_results.get("code_quality", {}).get("quality_score", 0)
        score += (quality / 100) * 20
        if quality >= 70:
            factors.append("Good code quality")
        
        # Security posture (10%)
        security = analysis_results.get("security", {}).get("risk_classification", {}).get("level")
        if security == "Low":
            score += 10
            factors.append("Minimal security concerns")
        elif security == "Medium":
            score += 5
        
        return {
            "sustainability_score": min(int(score), 100),
            "factors": factors,
            "sustainability_outlook": self._sustainability_outlook(int(score))
        }

    def _assess_abandonment_risk(self, repo_data: Dict, analysis_results: Dict) -> Dict[str, Any]:
        """Assess risk of project abandonment."""
        risk_score = 0
        risk_factors = []
        
        # Check commit frequency
        commits = repo_data.get("commits", [])
        if not commits:
            risk_score += 40
            risk_factors.append("No recent commits")
        
        # Check contributor health
        contributors = analysis_results.get("contributors", {})
        bus_factor = contributors.get("bus_factor", {}).get("bus_factor", 0)
        if bus_factor <= 1:
            risk_score += 25
            risk_factors.append("Critical bus factor - single point of failure")
        elif bus_factor <= 3:
            risk_score += 15
            risk_factors.append("Low contributor diversity")
        
        # Check for maintenance
        if not repo_data.get("last_commit_recent"):
            risk_score += 20
            risk_factors.append("Long time since last commit")
        
        # Check for issues
        issues = repo_data.get("issues", [])
        open_issues = len([i for i in issues if not i.get("closed")])
        if open_issues > 50:
            risk_score += 10
            risk_factors.append("High number of unresolved issues")
        
        return {
            "abandonment_risk_score": min(risk_score, 100),
            "risk_level": self._risk_level(risk_score),
            "risk_factors": risk_factors,
            "recommendation": self._abandonment_recommendation(risk_score)
        }

    def _project_growth(self, commits: List[Dict], contributors: List[Dict]) -> Dict[str, Any]:
        """Project future growth."""
        now = datetime.now()
        three_months_ago = now - timedelta(days=90)
        six_months_ago = now - timedelta(days=180)
        
        commits_3m = len([c for c in commits if self._parse_date(c.get("date")) > three_months_ago])
        commits_6m = len([c for c in commits if self._parse_date(c.get("date")) > six_months_ago])
        
        growth_rate = ((commits_3m - (commits_6m - commits_3m)) / max(commits_6m - commits_3m, 1)) if (commits_6m - commits_3m) > 0 else 0
        
        if growth_rate > 0.1:
            projection = "Expected to grow"
        elif growth_rate > -0.1:
            projection = "Expected to remain stable"
        else:
            projection = "Expected to decline"
        
        return {
            "projection": projection,
            "estimated_growth_rate": f"{growth_rate*100:.1f}%",
            "contributor_growth": len(contributors)
        }

    def _parse_date(self, date: Any) -> datetime:
        """Parse date string."""
        try:
            if isinstance(date, str):
                return datetime.fromisoformat(date.replace('Z', '+00:00'))
            return date if isinstance(date, datetime) else datetime.now()
        except:
            return datetime.now()

    def _sustainability_outlook(self, score: int) -> str:
        """Generate sustainability outlook."""
        if score >= 80:
            return "Highly sustainable and well-maintained"
        elif score >= 60:
            return "Good sustainability with active maintenance"
        elif score >= 40:
            return "Moderate sustainability - some concerns"
        else:
            return "Poor sustainability - significant concerns"

    def _risk_level(self, score: int) -> str:
        """Classify risk level."""
        if score >= 70:
            return "Critical"
        elif score >= 50:
            return "High"
        elif score >= 30:
            return "Medium"
        else:
            return "Low"

    def _abandonment_recommendation(self, score: int) -> str:
        """Generate recommendation based on abandonment risk."""
        if score >= 70:
            return "Project appears to be at high risk of abandonment - seek alternative solutions"
        elif score >= 50:
            return "Monitor project closely - consider having a backup plan"
        elif score >= 30:
            return "Project has moderate risk - diversify contributors"
        else:
            return "Project appears well-maintained - low abandonment risk"

    def _generate_reasoning(self, repo_data: Dict, analysis_results: Dict) -> str:
        """Generate overall reasoning for predictions."""
        health = analysis_results.get("health_score", {}).get("health_score", 0)
        
        if health >= 70:
            return "Strong indicators suggest this project is actively maintained and sustainable"
        elif health >= 50:
            return "Project shows moderate health with some areas needing attention"
        else:
            return "Project needs attention - low activity and maintenance indicators suggest potential issues"
