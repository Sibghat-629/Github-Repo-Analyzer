"""
Report Generator Module
Generates comprehensive analysis reports in multiple formats.
"""

from typing import Dict, Any
from datetime import datetime
import json


class ReportGenerator:
    """Generates analysis reports."""

    def __init__(self):
        self.report_data = {}

    def generate_full_report(self, analysis_results: Dict[str, Any]) -> str:
        """
        Generate comprehensive report markdown.
        
        Args:
            analysis_results: Complete analysis results from all engines
            
        Returns:
            Markdown formatted report
        """
        report = []
        
        report.append("# 📊 GitHub Advanced Analyzer Pro - Analysis Report")
        report.append(f"\n**Generated:** {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n")
        
        # Summary
        report.append(self._section_summary(analysis_results))
        
        # Tech Stack
        report.append(self._section_tech_stack(analysis_results))
        
        # Architecture
        report.append(self._section_architecture(analysis_results))
        
        # Health Score
        report.append(self._section_health(analysis_results))
        
        # Contributors
        report.append(self._section_contributors(analysis_results))
        
        # Security
        report.append(self._section_security(analysis_results))
        
        # Trends
        report.append(self._section_trends(analysis_results))
        
        # Predictions
        report.append(self._section_predictions(analysis_results))
        
        # Code Quality
        report.append(self._section_code_quality(analysis_results))
        
        # Features
        report.append(self._section_features(analysis_results))
        
        # Product Opportunities
        report.append(self._section_opportunities(analysis_results))
        
        # Recommendations
        report.append(self._section_recommendations(analysis_results))
        
        return "\n".join(report)

    def _section_summary(self, results: Dict) -> str:
        """Generate summary section."""
        section = ["## 📊 Summary\n"]
        
        if "health_score" in results:
            health = results["health_score"].get("health_score", 0)
            section.append(f"- **Repository Health:** {health}/100")
        
        if "contributors" in results:
            active = results["contributors"].get("active_contributors", 0)
            section.append(f"- **Active Contributors:** {active}")
        
        if "trends" in results:
            trend = results["trends"].get("overall_trend", "Unknown")
            section.append(f"- **Activity Trend:** {trend}")
        
        section.append("")
        return "\n".join(section)

    def _section_tech_stack(self, results: Dict) -> str:
        """Generate tech stack section."""
        section = ["## 🧬 Technology Stack\n"]
        
        if "tech_stack" in results:
            stack = results["tech_stack"]
            
            if stack.get("primary_language"):
                section.append(f"**Primary Language:** {stack['primary_language']}\n")
            
            if stack.get("languages"):
                langs = ", ".join([l["language"] for l in stack["languages"]])
                section.append(f"**Languages:** {langs}\n")
            
            if stack.get("frameworks"):
                section.append(f"**Frameworks:** {', '.join(stack['frameworks'])}\n")
            
            if stack.get("databases"):
                section.append(f"**Databases:** {', '.join(stack['databases'])}\n")
            
            if stack.get("devops_tools"):
                section.append(f"**DevOps Tools:** {', '.join(stack['devops_tools'])}\n")
            
            if stack.get("architecture_type"):
                arch = stack["architecture_type"]
                section.append(f"**Architecture:** {arch.get('type', 'Unknown')}\n")
        
        section.append("")
        return "\n".join(section)

    def _section_architecture(self, results: Dict) -> str:
        """Generate architecture section."""
        section = ["## 🏗️ Architecture Insights\n"]
        
        if "architecture" in results:
            arch = results["architecture"]
            
            if arch.get("backend_structure"):
                section.append(f"**Backend Pattern:** {arch['backend_structure'].get('structure_type', 'Unknown')}\n")
            
            if arch.get("api_style"):
                api = arch["api_style"]
                section.append(f"**API Style:** {api.get('style', 'Unknown')}\n")
            
            if arch.get("scalability_assessment"):
                scalability = arch["scalability_assessment"]
                section.append(f"**Scalability Score:** {scalability.get('scalability_score', 0)}/100")
                section.append(f"**Assessment:** {scalability.get('assessment', '')}\n")
            
            if arch.get("improvement_suggestions"):
                section.append("**Improvement Suggestions:**")
                for suggestion in arch["improvement_suggestions"]:
                    section.append(f"- {suggestion}")
                section.append("")
        
        section.append("")
        return "\n".join(section)

    def _section_health(self, results: Dict) -> str:
        """Generate health section."""
        section = ["## 📈 Repository Health\n"]
        
        if "health_score" in results:
            health = results["health_score"]
            section.append(f"**Score:** {health.get('health_score', 0)}/{health.get('max_score', 100)}\n")
            section.append(f"**Status:** {health.get('reasoning', '')}\n")
        
        section.append("")
        return "\n".join(section)

    def _section_contributors(self, results: Dict) -> str:
        """Generate contributors section."""
        section = ["## 👥 Contributor Analysis\n"]
        
        if "contributors" in results:
            contrib = results["contributors"]
            
            section.append(f"**Total Contributors:** {contrib.get('total_contributors', 0)}\n")
            
            if contrib.get("top_contributors"):
                section.append("**Top Contributors:**")
                for c in contrib["top_contributors"][:3]:
                    section.append(f"- {c.get('name')}: {c.get('commits')} commits ({c.get('percentage')})")
                section.append("")
            
            if contrib.get("ownership_risk"):
                risk = contrib["ownership_risk"]
                section.append(f"**Ownership Risk:** {risk.get('risk_level', 'Unknown')} - {risk.get('reason', '')}\n")
        
        section.append("")
        return "\n".join(section)

    def _section_security(self, results: Dict) -> str:
        """Generate security section."""
        section = ["## ⚠️ Security Analysis\n"]
        
        if "security" in results:
            security = results["security"]
            
            if security.get("risk_classification"):
                risk = security["risk_classification"]
                section.append(f"**Overall Risk Level:** {risk.get('level', 'Unknown')}\n")
            
            if security.get("vulnerable_dependencies"):
                vulns = security["vulnerable_dependencies"]
                if vulns:
                    section.append("**Vulnerable Dependencies:**")
                    for v in vulns[:5]:
                        section.append(f"- {v.get('package')} ({v.get('version')})")
                    section.append("")
            
            if security.get("recommendations"):
                section.append("**Recommendations:**")
                for rec in security["recommendations"]:
                    section.append(f"- {rec}")
                section.append("")
        
        section.append("")
        return "\n".join(section)

    def _section_trends(self, results: Dict) -> str:
        """Generate trends section."""
        section = ["## 📉 Activity Trends\n"]
        
        if "trends" in results:
            trends = results["trends"]
            
            if trends.get("overall_trend"):
                section.append(f"**Overall Trend:** {trends['overall_trend']}\n")
            
            if trends.get("commit_trends"):
                commits = trends["commit_trends"]
                section.append(f"**Commits (Last 30 days):** {commits.get('commits_last_month', 0)}")
                section.append(f"**Weekly Average:** {commits.get('weekly_average', 0)}\n")
            
            if trends.get("community_engagement"):
                engagement = trends["community_engagement"]
                section.append(f"**Community Engagement:** {engagement.get('engagement_level', 'Unknown')}\n")
        
        section.append("")
        return "\n".join(section)

    def _section_predictions(self, results: Dict) -> str:
        """Generate predictions section."""
        section = ["## 🔮 Predictions & Sustainability\n"]
        
        if "predictions" in results:
            pred = results["predictions"]
            
            if pred.get("sustainability_score"):
                section.append(f"**Sustainability Score:** {pred['sustainability_score'].get('sustainability_score', 0)}/100")
                section.append(f"**Outlook:** {pred['sustainability_score'].get('sustainability_outlook', '')}\n")
            
            if pred.get("activity_prediction"):
                activity = pred["activity_prediction"]
                section.append(f"**Activity Prediction:** {activity.get('prediction', 'Unknown')}\n")
            
            if pred.get("abandonment_risk"):
                abandon = pred["abandonment_risk"]
                section.append(f"**Abandonment Risk:** {abandon.get('risk_level', 'Unknown')}")
                section.append(f"**Recommendation:** {abandon.get('recommendation', '')}\n")
        
        section.append("")
        return "\n".join(section)

    def _section_code_quality(self, results: Dict) -> str:
        """Generate code quality section."""
        section = ["## 📊 Code Quality\n"]
        
        if "code_quality" in results:
            quality = results["code_quality"]
            
            if quality.get("quality_score"):
                section.append(f"**Quality Score:** {quality['quality_score']}/100\n")
            
            if quality.get("test_coverage"):
                tests = quality["test_coverage"]
                section.append(f"**Test Coverage:** {tests.get('estimated_coverage', 'Unknown')}\n")
            
            if quality.get("refactoring_suggestions"):
                section.append("**Improvements Needed:**")
                for sugg in quality["refactoring_suggestions"][:3]:
                    section.append(f"- {sugg}")
                section.append("")
        
        section.append("")
        return "\n".join(section)

    def _section_features(self, results: Dict) -> str:
        """Generate features section."""
        section = ["## 🚀 Feature Suggestions\n"]
        section.append("- Implement automated API documentation generation")
        section.append("- Add performance monitoring and alerting")
        section.append("- Create contributor onboarding automation")
        section.append("- Develop security vulnerability scanning pipeline")
        section.append("- Implement automated code review bot")
        section.append("")
        return "\n".join(section)

    def _section_opportunities(self, results: Dict) -> str:
        """Generate product opportunities section."""
        section = ["## 💰 Product & Business Opportunities\n"]
        section.append("- **SaaS Analytics:** Build a hosted analytics platform for enterprise developers")
        section.append("- **Security Audit Service:** Offer professional security analysis as a service")
        section.append("- **Team Dashboard:** Create collaborative developer intelligence dashboard")
        section.append("- **Integration Marketplace:** Build ecosystem integrations (Slack, Teams, Jira)")
        section.append("- **Enterprise Consulting:** Provide architecture and optimization consulting")
        section.append("")
        return "\n".join(section)

    def _section_recommendations(self, results: Dict) -> str:
        """Generate recommendations section."""
        section = ["## ✅ Actionable Recommendations\n"]
        
        recommendations = []
        
        # Health recommendations
        if "health_score" in results:
            health = results["health_score"].get("health_score", 0)
            if health < 50:
                recommendations.append("🔴 **Critical:** Increase maintenance activity and improve health metrics")
            elif health < 70:
                recommendations.append("🟡 **Important:** Address identified health issues to improve sustainability")
        
        # Security recommendations
        if "security" in results:
            security_level = results["security"].get("risk_classification", {}).get("level")
            if security_level == "High":
                recommendations.append("🔴 **Critical:** Conduct comprehensive security audit and dependency review")
        
        # Contributor recommendations
        if "contributors" in results:
            risk = results["contributors"].get("ownership_risk", {}).get("risk_level")
            if risk == "High":
                recommendations.append("🟡 **Important:** Increase team size and reduce single-point-of-failure risk")
        
        # Architecture recommendations
        if "architecture" in results:
            improvements = results["architecture"].get("improvement_suggestions", [])
            if improvements:
                recommendations.append(f"📋 **Improvements:** {improvements[0]}")
        
        for rec in recommendations:
            section.append(f"- {rec}")
        
        if not recommendations:
            section.append("- Project shows good health across all metrics")
        
        section.append("")
        return "\n".join(section)

    def generate_json_report(self, analysis_results: Dict[str, Any]) -> str:
        """Generate JSON formatted report."""
        return json.dumps(analysis_results, indent=2, default=str)

    def save_report(self, content: str, filepath: str) -> None:
        """Save report to file."""
        try:
            with open(filepath, 'w') as f:
                f.write(content)
            print(f"Report saved to {filepath}")
        except Exception as e:
            print(f"Error saving report: {e}")
