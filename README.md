# GitHub Advanced Analyzer Pro

A comprehensive system for analyzing GitHub repositories across multiple dimensions: tech stack, architecture, security, code quality, trends, predictions, and product strategy.

## ⚡ Important: NO API Keys or Config Required!

✅ **NO .env file needed**
✅ **NO OpenAI API key needed**
✅ **NO Claude API key needed**
✅ **NO LLM required**
✅ **Completely local & offline**

See [API_KEYS_GUIDE.md](API_KEYS_GUIDE.md) for details.

---

## 🖥️ 3 Ways to Use

1. **🌐 Web UI (Easiest)** - Interactive dashboard with charts and export
2. **💻 CLI** - Command-line tool for batch processing
3. **🐍 Python API** - Direct integration into your code

## 🎯 Features

### 📊 Analysis Engines

1. **Repository Health Engine** - Evaluates commit frequency, PR merge rates, issue resolution time, and release consistency
2. **Contributor Intelligence** - Identifies top contributors, contribution imbalance, bus factor, and ownership risks
3. **Tech Stack Detection** - Detects languages, frameworks, libraries, databases, and DevOps tools
4. **System Architecture Analysis** - Analyzes backend structure, frontend framework, API style, and scalability
5. **Security Analysis** - Detects vulnerable dependencies, exposed secrets, and insecure practices
6. **Code Quality Engine** - Analyzes complexity, structure, test coverage, and refactoring needs
7. **Activity & Trend Analysis** - Identifies growth/decline trends, maintenance consistency, community engagement
8. **Predictive Engine** - Predicts future activity, sustainability, and abandonment risk

### 🚀 Advanced Features

- Deep system design understanding
- Architecture evolution recommendations
- Scaling strategies
- Product & monetization opportunities
- Comprehensive risk analysis
- Community engagement metrics
- Actionable improvement suggestions

## 📦 Installation

```bash
# Install dependencies
pip install -r requirements.txt

# Or install as package (in development)
pip install -e .
```

## 🚀 Quick Start

### Option 1: Web UI (Recommended for Beginners)

```bash
# Run the interactive web dashboard
streamlit run app.py
```

Opens at `http://localhost:8501`

**Features:**
- Beautiful interactive dashboard
- Multiple input modes (Demo / Upload JSON / GitHub URL)
- Real-time charts and visualizations
- Download reports (Markdown & JSON)
- **No GitHub API key required!**

**What you can do:**
- ✅ Try demo data instantly
- ✅ Upload your own repository data (JSON)
- ✅ (Optional) Connect GitHub with API key for auto-fetch

### Option 2: Command Line

```bash
python -m github_analyzer.cli --demo
```

Or with data:
```bash
python -m github_analyzer.cli --input repo_data.json --output report.md
```

**CLI Options:**
```
--demo              Run with sample data
--input FILE        Input JSON with repository data
--output FILE       Save report to file
--json             Output as JSON
--summary          Print summary only
--save-results FILE Save analysis results
```

### Option 3: Python API

```python
from github_analyzer.analyzer import GitHubAdvancedAnalyzer

analyzer = GitHubAdvancedAnalyzer()
repo_data = analyzer.load_from_file("repo_data.json")
results = analyzer.analyze(repo_data)
print(analyzer.get_summary())
```

## 🔑 GitHub API Key - FAQs

### ❓ Do I need a GitHub API key?

**Answer: NO!** It's completely optional.

### 📋 How does it work without a key?

**3 Input Modes:**

1. **📌 Demo Data** (No setup)
   - Instant analysis on sample data
   - Perfect for trying it out

2. **📂 Upload JSON** (No key needed)
   - Paste your repository data
   - Use pre-exported GitHub data

3. **🔗 GitHub URL** (Optional key)
   - **With key** → Auto-fetches data from GitHub
   - **Without key** → Paste repo data manually

### 🔑 Getting a GitHub API Key (Optional)

If you want auto-fetching from GitHub:

1. Visit: https://github.com/settings/tokens
2. Click "Generate new token (classic)"
3. Select scopes: `public_repo`
4. Copy the token
5. Paste in the UI when prompted

### 💡 Recommended Setup

```bash
# Method 1: Use demo data (easiest)
streamlit run app.py
# → Click "Demo Data" → Run Analysis

# Method 2: Fetch data with script
python fetch_github_data.py --repo owner/repo --output data.json

# Method 3: Use UI to fetch with API key
streamlit run app.py
# → Select "GitHub URL" → Paste API key → Enter URL
```

## 📊 What Gets Analyzed

1. **📈 Repository Health** - Commit frequency, PR rates, issue resolution
2. **👥 Contributors** - Top contributors, bus factor, ownership risks
3. **🧬 Tech Stack** - Languages, frameworks, databases, DevOps tools
4. **🏗️ Architecture** - System design, scalability, API style
5. **🔐 Security** - Vulnerable dependencies, exposed secrets, risks
6. **📊 Code Quality** - Complexity, test coverage, refactoring needs
7. **📉 Activity Trends** - Growth/decline patterns, engagement
8. **🔮 Predictions** - Sustainability score, abandonment risk

## 📥 Input Data Format

```json
{
  "url": "https://github.com/owner/repo",
  "commits": [
    {
      "hash": "abc123",
      "message": "Add feature",
      "author": "Dev Name",
      "date": "2024-04-15T10:00:00Z"
    }
  ],
  "pull_requests": [...],
  "issues": [...],
  "contributors": [...],
  "releases": [...],
  "files": [...],
  "dependencies": {...}
}
```

### Get Repository Data

**Option A: Use the fetcher script**
```bash
python fetch_github_data.py --repo owner/repo --output repo_data.json
```

**Option B: Export from GitHub (manual)**
- Use GitHub API directly
- Export with GitHub CLI
- Use third-party tools

**Option C: Use demo data**
```bash
python fetch_github_data.py --demo --output sample_data.json
```

## 📤 Output Formats

### Web UI Exports
- 📄 Markdown report (human-readable)
- 📋 JSON report (machine-readable)

### CLI Outputs
- Default: Markdown to console
- `--json`: JSON format
- `--output file.md`: Save to file
- `--save-results`: Save raw analysis data

## 📋 Analysis Output

The system generates comprehensive reports including:

- **Summary** - Quick overview
- **Tech Stack** - Languages, frameworks, databases, tools
- **Architecture** - System design, scalability assessment
- **Health Score** - Repository health (0-100)
- **Contributors** - Top contributors, bus factor analysis
- **Security** - Risk assessment, vulnerability detection
- **Trends** - Activity patterns, community engagement
- **Predictions** - Future outlook, sustainability
- **Code Quality** - Quality metrics, refactoring suggestions
- **Feature Suggestions** - Recommended improvements
- **Product Opportunities** - Business and monetization ideas
- **Recommendations** - Actionable next steps

## 🏗️ Project Structure

```
github_analyzer/
├── __init__.py
├── __main__.py
├── analyzer.py                 # Main orchestrator
├── cli.py                      # Command-line interface
├── engines/                    # Analysis engines
│   ├── __init__.py
│   ├── health_engine.py
│   ├── contributor_engine.py
│   ├── tech_stack_engine.py
│   ├── architecture_engine.py
│   ├── security_engine.py
│   ├── code_quality_engine.py
│   ├── activity_engine.py
│   └── predictive_engine.py
└── utils/                      # Utilities
    ├── __init__.py
    ├── data_collector.py       # Data collection & normalization
    └── report_generator.py     # Report generation
```

## 🔐 Security & Privacy

- This tool analyzes repository metadata, not private code
- No data is sent to external services by default
- Can run locally or in your own infrastructure
- Respects GitHub API rate limits

## � Analysis Output

The system generates comprehensive reports including:

- **Summary** - Quick overview
- **Tech Stack** - Languages, frameworks, databases, tools
- **Architecture** - System design, scalability assessment
- **Health Score** - Repository health (0-100)
- **Contributors** - Top contributors, bus factor analysis
- **Security** - Risk assessment, vulnerability detection
- **Trends** - Activity patterns, community engagement
- **Predictions** - Future outlook, sustainability
- **Code Quality** - Quality metrics, refactoring suggestions
- **Feature Suggestions** - Recommended improvements
- **Product Opportunities** - Business and monetization ideas
- **Recommendations** - Actionable next steps

## 🏗️ Project Structure

```
github_analyzer/
├── __init__.py
├── __main__.py
├── analyzer.py                 # Main orchestrator
├── cli.py                      # Command-line interface
├── engines/                    # Analysis engines
│   ├── __init__.py
│   ├── health_engine.py
│   ├── contributor_engine.py
│   ├── tech_stack_engine.py
│   ├── architecture_engine.py
│   ├── security_engine.py
│   ├── code_quality_engine.py
│   ├── activity_engine.py
│   └── predictive_engine.py
└── utils/                      # Utilities
    ├── __init__.py
    ├── data_collector.py       # Data collection & normalization
    └── report_generator.py     # Report generation

app.py                          # Streamlit web UI
fetch_github_data.py            # GitHub data fetcher
```

## 📝 Example Usage

### 1. Quick Test (5 seconds)

```bash
streamlit run app.py
# → Click "Demo Data" → Click "Run Analysis"
```

### 2. Analyze Your GitHub Repo

```bash
# Option A: With API key (auto-fetches)
streamlit run app.py
# → Paste GitHub URL and API key

# Option B: Without API key
python fetch_github_data.py --repo owner/repo --output data.json
streamlit run app.py
# → Upload data.json
```

### 3. Batch Analysis (CLI)

```bash
python -m github_analyzer.cli --input repo_data.json --output report.md
python -m github_analyzer.cli --input repo_data.json --json --output report.json
```

## 🔒 Security & Privacy

- All analysis runs **locally** - no external API calls by default
- GitHub API key never stored or logged
- No data sent to remote servers
- Works completely offline (except GitHub API calls if enabled)
- Respects GitHub API rate limits

## 🎯 Use Cases

1. **Due Diligence** - Evaluate open source projects before integration
2. **Technical Decision Making** - Understand codebase health
3. **Risk Assessment** - Identify security and maintenance risks
4. **Team Planning** - Assess contributor capacity
5. **Investment Analysis** - Evaluate project sustainability
6. **Competitive Analysis** - Compare technology stacks
7. **Acquisition Evaluation** - Technical due diligence

## 🚀 Advanced Usage

### Custom Analysis Engines

```python
from github_analyzer.engines import RepositoryHealthEngine

engine = RepositoryHealthEngine()
results = engine.calculate_health_score(repo_data)
```

### Generate Different Reports

```python
analyzer = GitHubAdvancedAnalyzer()
results = analyzer.analyze(repo_data)

# Markdown
md = analyzer.generate_report("markdown")

# JSON
json_data = analyzer.generate_report("json")

# Save
analyzer.save_results("results.json")
```

### Fetch GitHub Data Programmatically

```python
from fetch_github_data import GitHubDataFetcher

fetcher = GitHubDataFetcher(api_key="your_token")
data = fetcher.fetch_from_github("owner/repo")
```

## ❓ Common Questions

**Q: Do I need a GitHub API key?**
A: No! It's optional. Works great without it.

**Q: What data do I need?**
A: Repository metadata (commits, PRs, issues, contributors).

**Q: Can I run this offline?**
A: Yes, completely offline (except GitHub API calls if enabled).

**Q: How accurate is the analysis?**
A: Depends on the quality of input data. More commits/history = better analysis.

**Q: Can I integrate this into my app?**
A: Yes! Use the Python API directly.

**Q: What formats can I export?**
A: Markdown and JSON formats supported.

## 📞 Support

- Check UI tooltips for help
- Review examples above
- Use `--help` flag on CLI
- See UI_GUIDE.md for dashboard help

## 📄 License

This project is provided as-is for analysis and evaluation purposes.

## 🤝 Contributing

Contributions and improvements are welcome!

---

**GitHub Advanced Analyzer Pro v1.0.0** - Deep Repository Intelligence System

Made with ❤️ for developers, architects, and decision makers.
