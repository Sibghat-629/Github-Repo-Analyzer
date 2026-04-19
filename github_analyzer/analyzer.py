"""
Main Analyzer Module
Orchestrates all analysis engines and coordinates the analysis pipeline.
"""

from typing import Dict, Any, Optional
from github_analyzer.engines import (
    RepositoryHealthEngine,
    ContributorIntelligence,
    TechStackDetection,
    SystemArchitectureAnalysis,
    SecurityAnalysis,
    CodeQualityEngine,
    ActivityTrendAnalysis,
    PredictiveEngine
)
from github_analyzer.utils import DataCollector, ReportGenerator


class GitHubAdvancedAnalyzer:
    """Main analyzer coordinating all analysis engines."""

    def __init__(self):
        """Initialize all analysis engines."""
        self.health_engine = RepositoryHealthEngine()
        self.contributor_engine = ContributorIntelligence()
        self.tech_stack_engine = TechStackDetection()
        self.architecture_engine = SystemArchitectureAnalysis()
        self.security_engine = SecurityAnalysis()
        self.code_quality_engine = CodeQualityEngine()
        self.activity_engine = ActivityTrendAnalysis()
        self.predictive_engine = PredictiveEngine()
        
        self.data_collector = DataCollector()
        self.report_generator = ReportGenerator()
        
        self.analysis_results = {}

    def analyze(self, repo_data: Dict[str, Any]) -> Dict[str, Any]:
        """
        Run complete analysis on repository data.
        
        Args:
            repo_data: Collected repository data
            
        Returns:
            Complete analysis results from all engines
        """
        print("\n🔍 Starting GitHub Advanced Analysis...\n")
        
        # Normalize data
        normalized_data = self.data_collector.normalize_data(repo_data)
        
        # Run all analysis engines
        print("📊 Running Repository Health Analysis...")
        health_results = self.health_engine.calculate_health_score(normalized_data)
        self.analysis_results["health_score"] = health_results
        
        print("👥 Running Contributor Intelligence...")
        contributor_results = self.contributor_engine.analyze_contributors(normalized_data)
        self.analysis_results["contributors"] = contributor_results
        
        print("🧬 Running Tech Stack Detection...")
        tech_stack_results = self.tech_stack_engine.detect_tech_stack(normalized_data)
        self.analysis_results["tech_stack"] = tech_stack_results
        
        print("🏗️ Running System Architecture Analysis...")
        architecture_results = self.architecture_engine.analyze_architecture(
            normalized_data, tech_stack_results
        )
        self.analysis_results["architecture"] = architecture_results
        
        print("🔐 Running Security Analysis...")
        security_results = self.security_engine.analyze_security(normalized_data)
        self.analysis_results["security"] = security_results
        
        print("📊 Running Code Quality Analysis...")
        code_quality_results = self.code_quality_engine.analyze_code_quality(normalized_data)
        self.analysis_results["code_quality"] = code_quality_results
        
        print("📉 Running Activity & Trend Analysis...")
        activity_results = self.activity_engine.analyze_trends(normalized_data)
        self.analysis_results["trends"] = activity_results
        
        print("🔮 Running Predictive Analysis...")
        predictive_results = self.predictive_engine.predict_future(
            normalized_data, self.analysis_results
        )
        self.analysis_results["predictions"] = predictive_results
        
        print("\n✅ Analysis Complete!\n")
        
        return self.analysis_results

    def get_summary(self) -> str:
        """Get executive summary."""
        if not self.analysis_results:
            return "No analysis results available. Run analyze() first."
        
        lines = []
        lines.append("=" * 60)
        lines.append("📊 GITHUB ADVANCED ANALYZER - EXECUTIVE SUMMARY")
        lines.append("=" * 60)
        
        # Health
        health = self.analysis_results.get("health_score", {}).get("health_score", 0)
        lines.append(f"\n📈 Repository Health: {health}/100")
        
        # Tech Stack
        tech = self.analysis_results.get("tech_stack", {})
        lines.append(f"🧬 Primary Technology: {tech.get('primary_language', 'Unknown')}")
        
        # Contributors
        contrib = self.analysis_results.get("contributors", {})
        lines.append(f"👥 Active Contributors: {contrib.get('active_contributors', 0)}")
        
        # Trends
        trends = self.analysis_results.get("trends", {})
        lines.append(f"📉 Activity Trend: {trends.get('overall_trend', 'Unknown')}")
        
        # Risk
        security = self.analysis_results.get("security", {})
        risk = security.get("risk_classification", {}).get("level", "Unknown")
        lines.append(f"⚠️ Security Risk Level: {risk}")
        
        # Sustainability
        pred = self.analysis_results.get("predictions", {})
        sustainability = pred.get("sustainability_score", {}).get("sustainability_score", 0)
        lines.append(f"🔮 Sustainability Score: {sustainability}/100")
        
        lines.append("\n" + "=" * 60)
        
        return "\n".join(lines)

    def generate_report(self, output_format: str = "markdown", filepath: Optional[str] = None) -> str:
        """
        Generate report in specified format.
        
        Args:
            output_format: 'markdown' or 'json'
            filepath: Optional file path to save report
            
        Returns:
            Report content
        """
        if output_format == "json":
            report = self.report_generator.generate_json_report(self.analysis_results)
        else:  # Default to markdown
            report = self.report_generator.generate_full_report(self.analysis_results)
        
        if filepath:
            self.report_generator.save_report(report, filepath)
        
        return report

    def load_from_file(self, filepath: str) -> Dict[str, Any]:
        """Load repository data from JSON file."""
        return self.data_collector.load_from_json(filepath)

    def save_results(self, filepath: str) -> None:
        """Save analysis results to JSON file."""
        self.data_collector.save_to_json(self.analysis_results, filepath)


def main():
    """Entry point for module."""
    print("GitHub Advanced Analyzer Pro - Ready for analysis")
    return GitHubAdvancedAnalyzer()


if __name__ == "__main__":
    main()
