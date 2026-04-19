"""
GitHub Data Fetcher - Collects repository data for analysis
Supports: GitHub API, local repos, and manual input
"""

import json
import argparse
import sys
from pathlib import Path
from typing import Dict, Any, Optional

try:
    from github import Github
    GITHUB_AVAILABLE = True
except ImportError:
    GITHUB_AVAILABLE = False


class GitHubDataFetcher:
    """Fetches repository data from GitHub."""

    def __init__(self, api_key: Optional[str] = None):
        """Initialize fetcher with optional API key."""
        self.api_key = api_key
        self.github = None
        
        if api_key and GITHUB_AVAILABLE:
            try:
                self.github = Github(api_key)
            except Exception as e:
                print(f"⚠️ Warning: Could not initialize GitHub API: {e}")

    def fetch_from_github(self, repo_url: str) -> Dict[str, Any]:
        """
        Fetch repository data from GitHub.
        
        Args:
            repo_url: GitHub repository URL or owner/repo format
            
        Returns:
            Repository data
        """
        if not self.github:
            print("❌ Error: GitHub API not available. Install PyGithub: pip install PyGithub")
            return {}
        
        try:
            # Parse URL
            if repo_url.startswith("https://github.com/"):
                repo_url = repo_url.replace("https://github.com/", "").rstrip("/")
            
            repo = self.github.get_repo(repo_url)
            
            print(f"📥 Fetching data for {repo.full_name}...")
            
            # Collect data
            commits = self._fetch_commits(repo)
            pull_requests = self._fetch_prs(repo)
            issues = self._fetch_issues(repo)
            contributors = self._fetch_contributors(repo)
            releases = self._fetch_releases(repo)
            files = self._fetch_files(repo)
            dependencies = self._fetch_dependencies(repo)
            readme = self._fetch_readme(repo)
            code_samples = self._fetch_code_samples(repo, files)
            
            return {
                "url": repo.html_url,
                "name": repo.name,
                "description": repo.description,
                "commits": commits,
                "pull_requests": pull_requests,
                "issues": issues,
                "contributors": contributors,
                "releases": releases,
                "files": files,
                "code_samples": code_samples,
                "dependencies": dependencies,
                "readme": readme,
                "last_commit_recent": len(commits) > 0,
                "dependencies_updated": len(dependencies) > 0,
            }
        
        except Exception as e:
            print(f"❌ Error fetching repository: {e}")
            return {}

    def _fetch_commits(self, repo, limit: int = 100) -> list:
        """Fetch recent commits."""
        try:
            commits = []
            for commit in repo.get_commits()[:limit]:
                commits.append({
                    "hash": commit.sha[:8],
                    "message": commit.commit.message.split('\n')[0],
                    "author": commit.commit.author.name,
                    "date": commit.commit.author.date.isoformat(),
                    "files_changed": len(commit.files) if hasattr(commit, 'files') else 0
                })
            return commits
        except Exception as e:
            print(f"⚠️ Warning: Could not fetch commits: {e}")
            return []

    def _fetch_prs(self, repo, limit: int = 50) -> list:
        """Fetch pull requests."""
        try:
            prs = []
            for pr in repo.get_pulls(state="all")[:limit]:
                prs.append({
                    "id": pr.number,
                    "title": pr.title,
                    "merged": pr.merged,
                    "date": pr.created_at.isoformat(),
                    "author": pr.user.login,
                    "review_comments": pr.review_comments
                })
            return prs
        except Exception as e:
            print(f"⚠️ Warning: Could not fetch PRs: {e}")
            return []

    def _fetch_issues(self, repo, limit: int = 50) -> list:
        """Fetch issues."""
        try:
            issues = []
            for issue in repo.get_issues(state="all")[:limit]:
                issues.append({
                    "id": issue.number,
                    "title": issue.title,
                    "closed": issue.state == "closed",
                    "date": issue.created_at.isoformat(),
                    "labels": [label.name for label in issue.labels]
                })
            return issues
        except Exception as e:
            print(f"⚠️ Warning: Could not fetch issues: {e}")
            return []

    def _fetch_contributors(self, repo, limit: int = 100) -> list:
        """Fetch contributors."""
        try:
            contributors = []
            for contributor in repo.get_contributors()[:limit]:
                contributors.append({
                    "name": contributor.name or contributor.login,
                    "login": contributor.login,
                    "commits": contributor.contributions,
                    "avatar": contributor.avatar_url
                })
            return contributors
        except Exception as e:
            print(f"⚠️ Warning: Could not fetch contributors: {e}")
            return []

    def _fetch_releases(self, repo, limit: int = 20) -> list:
        """Fetch releases."""
        try:
            releases = []
            for release in repo.get_releases()[:limit]:
                releases.append({
                    "tag_name": release.tag_name,
                    "name": release.title,
                    "date": release.published_at.isoformat() if release.published_at else None,
                    "prerelease": release.prerelease
                })
            return releases
        except Exception as e:
            print(f"⚠️ Warning: Could not fetch releases: {e}")
            return []

    def _fetch_files(self, repo) -> list:
        """Fetch file listing recursively."""
        try:
            files = []
            default_branch = repo.default_branch
            tree = repo.get_git_tree(default_branch, recursive=True).tree
            for item in tree:
                if item.type == "blob":
                    files.append(item.path)
            return files
        except Exception as e:
            print(f"⚠️ Warning: Could not fetch files: {e}")
            return []

    def _fetch_code_samples(self, repo, files: list) -> dict:
        """Fetch content of a few key code files for deep analysis."""
        code_samples = {}
        target_exts = {'.py', '.js', '.ts', '.tsx', '.jsx', '.java', '.go', '.cpp', '.c', '.rs'}
        
        # Filter source files
        source_files = [f for f in files if any(f.endswith(ext) for ext in target_exts)]
        
        # Pick up to 8 important looking files (avoiding minified, tests if possible, unless we want to see tests)
        important_files = [f for f in source_files if not "test" in f.lower() and not ".min." in f][:8]
        if not important_files:
             important_files = source_files[:5]
             
        for file_path in important_files:
            try:
                content_file = repo.get_contents(file_path)
                # Ensure it's not too large
                if content_file.size < 50000:  # < 50KB to respect limits
                    content = content_file.decoded_content.decode('utf-8')
                    # Snip to first 500 lines
                    lines = content.split('\n')[:500]
                    code_samples[file_path] = '\n'.join(lines)
            except Exception:
                pass
                
        return code_samples

    def _fetch_dependencies(self, repo) -> dict:
        """Fetch dependencies from package files."""
        dependencies = {}
        
        try:
            # Try requirements.txt
            try:
                req_file = repo.get_contents("requirements.txt")
                for line in req_file.decoded_content.decode().split('\n'):
                    if '==' in line:
                        name, version = line.split('==')
                        dependencies[name.strip()] = version.strip()
            except:
                pass
            
            # Try package.json
            try:
                pkg_file = repo.get_contents("package.json")
                import json as json_lib
                pkg_data = json_lib.loads(pkg_file.decoded_content.decode())
                if "dependencies" in pkg_data:
                    dependencies.update(pkg_data["dependencies"])
            except:
                pass
        
        except Exception as e:
            print(f"⚠️ Warning: Could not fetch dependencies: {e}")
        
        return dependencies

    def _fetch_readme(self, repo) -> str:
        """Fetch README content."""
        try:
            readme = repo.get_contents("README.md")
            return readme.decoded_content.decode()[:1000]
        except:
            try:
                readme = repo.get_contents("readme.md")
                return readme.decoded_content.decode()[:1000]
            except:
                return ""


def main():
    """CLI for data fetching."""
    parser = argparse.ArgumentParser(description="Fetch GitHub repository data")
    
    parser.add_argument(
        "--repo",
        type=str,
        required=True,
        help="GitHub repository (owner/repo or full URL)"
    )
    
    parser.add_argument(
        "--token",
        type=str,
        help="GitHub API token (optional for public repos)"
    )
    
    parser.add_argument(
        "--output",
        type=str,
        default="repo_data.json",
        help="Output JSON file"
    )
    
    parser.add_argument(
        "--demo",
        action="store_true",
        help="Use demo data instead"
    )
    
    args = parser.parse_args()
    
    if args.demo:
        from github_analyzer.cli import create_sample_data
        data = create_sample_data()
        print("📌 Using demo data")
    else:
        if not GITHUB_AVAILABLE:
            print("⚠️ PyGithub not installed. Install with: pip install PyGithub")
            print("Or use --demo flag for sample data")
            return 1
        
        fetcher = GitHubDataFetcher(api_key=args.token)
        data = fetcher.fetch_from_github(args.repo)
        
        if not data:
            print("❌ Failed to fetch repository data")
            return 1
    
    # Save data
    try:
        with open(args.output, 'w') as f:
            json.dump(data, f, indent=2, default=str)
        print(f"✅ Data saved to {args.output}")
        print(f"💡 Use it with: python -m github_analyzer.cli --input {args.output}")
    except Exception as e:
        print(f"❌ Error saving file: {e}")
        return 1
    
    return 0


if __name__ == "__main__":
    sys.exit(main())
