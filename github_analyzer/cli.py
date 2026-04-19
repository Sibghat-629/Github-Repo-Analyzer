"""
Command-Line Interface for GitHub Advanced Analyzer Pro
"""

import argparse
import sys
from pathlib import Path
from github_analyzer.analyzer import GitHubAdvancedAnalyzer


def create_sample_data() -> dict:
    """Create sample repository data for demonstration."""
    return {
        "url": "https://github.com/example/repo",
        "commits": [
            {
                "hash": "abc123",
                "message": "Add feature X",
                "author": "Developer 1",
                "date": "2024-04-15T10:00:00Z",
                "files_changed": 5
            },
            {
                "hash": "def456",
                "message": "Fix bug in feature Y",
                "author": "Developer 2",
                "date": "2024-04-14T15:30:00Z",
                "files_changed": 3
            },
            {
                "hash": "ghi789",
                "message": "Update documentation",
                "author": "Developer 1",
                "date": "2024-04-10T09:00:00Z",
                "files_changed": 2
            }
        ],
        "contributors": [
            {"name": "Developer 1", "commits": 45, "last_commit_date": "2024-04-15T10:00:00Z"},
            {"name": "Developer 2", "commits": 32, "last_commit_date": "2024-04-14T15:30:00Z"},
            {"name": "Developer 3", "commits": 18, "last_commit_date": "2024-03-20T12:00:00Z"},
        ],
        "pull_requests": [
            {"id": 1, "title": "Feature A", "merged": True, "date": "2024-04-13T00:00:00Z", "author": "Developer 1"},
            {"id": 2, "title": "Feature B", "merged": True, "date": "2024-04-12T00:00:00Z", "author": "Developer 2"},
            {"id": 3, "title": "WIP Feature C", "merged": False, "date": "2024-04-15T00:00:00Z", "author": "Developer 3"},
        ],
        "issues": [
            {"id": 1, "title": "Bug in feature X", "closed": True, "date": "2024-04-05T00:00:00Z"},
            {"id": 2, "title": "Performance issue", "closed": False, "date": "2024-04-10T00:00:00Z"},
            {"id": 3, "title": "Documentation missing", "closed": True, "date": "2024-04-08T00:00:00Z"},
        ],
        "releases": [
            {"tag_name": "v1.0.0", "name": "Version 1.0.0", "date": "2024-03-01T00:00:00Z"},
            {"tag_name": "v1.1.0", "name": "Version 1.1.0", "date": "2024-04-01T00:00:00Z"},
        ],
        "files": [
            "src/main.py",
            "src/utils.py",
            "src/api.py",
            "tests/test_main.py",
            "tests/test_utils.py",
            "README.md",
            "requirements.txt",
            "docker-compose.yml",
            "Dockerfile",
            ".github/workflows/ci.yml",
        ],
        "dependencies": {
            "requests": "2.28.0",
            "flask": "2.3.0",
            "sqlalchemy": "2.0.0",
            "pytest": "7.0.0",
            "black": "23.0.0",
            "redis": "4.5.0",
        },
        "readme": """
        # Example Repository
        A sample Python project demonstrating modern development practices.
        
        ## Features
        - REST API with Flask
        - Database with SQLAlchemy
        - Docker containerization
        - CI/CD with GitHub Actions
        """,
        "code_samples": {
            "src/api.py": """
from flask import Flask
app = Flask(__name__)

@app.route('/api/data')
def get_data():
    try:
        data = fetch_from_db()
        return {'status': 'ok', 'data': data}
    except Exception as e:
        return {'error': str(e)}, 500
            """,
            "src/utils.py": """
import redis

def cache_result(key, value):
    r = redis.Redis()
    r.set(key, value)
    
def get_cached(key):
    r = redis.Redis()
    return r.get(key)
            """
        },
        "last_commit_recent": True,
        "dependencies_updated": True,
        "security_patches_applied": True,
        "documentation_updated": True,
        "ci_cd_active": True,
    }


def main():
    """Main CLI entry point."""
    parser = argparse.ArgumentParser(
        description="GitHub Advanced Analyzer Pro - Deep repository analysis",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  python -m github_analyzer.cli --demo
  python -m github_analyzer.cli --input repo_data.json --output report.md
  python -m github_analyzer.cli --json --input data.json
        """
    )
    
    parser.add_argument(
        "--demo",
        action="store_true",
        help="Run analysis with sample data (no input required)"
    )
    
    parser.add_argument(
        "--input",
        type=str,
        help="Input JSON file with repository data"
    )
    
    parser.add_argument(
        "--output",
        type=str,
        help="Output file for report (default: report.md)"
    )
    
    parser.add_argument(
        "--json",
        action="store_true",
        help="Output as JSON instead of Markdown"
    )
    
    parser.add_argument(
        "--summary",
        action="store_true",
        help="Print executive summary only"
    )
    
    parser.add_argument(
        "--save-results",
        type=str,
        help="Save raw analysis results to JSON file"
    )
    
    args = parser.parse_args()
    
    # Determine input source
    if args.demo:
        repo_data = create_sample_data()
        print("📌 Using sample repository data for demonstration...")
    elif args.input:
        print(f"📂 Loading repository data from {args.input}...")
        analyzer = GitHubAdvancedAnalyzer()
        repo_data = analyzer.load_from_file(args.input)
        if not repo_data:
            print("❌ Error: Could not load input file")
            return 1
    else:
        print("❌ Error: Specify --demo or --input")
        parser.print_help()
        return 1
    
    # Run analysis
    analyzer = GitHubAdvancedAnalyzer()
    results = analyzer.analyze(repo_data)
    
    # Output results
    if args.summary:
        print(analyzer.get_summary())
    else:
        # Generate report
        output_format = "json" if args.json else "markdown"
        output_file = args.output or ("report.json" if args.json else "report.md")
        
        report = analyzer.generate_report(
            output_format=output_format,
            filepath=output_file
        )
        
        if not args.output:
            print(report)
    
    # Save results if requested
    if args.save_results:
        analyzer.save_results(args.save_results)
        print(f"\n✅ Analysis results saved to {args.save_results}")
    
    return 0


if __name__ == "__main__":
    sys.exit(main())
