# GitHub Advanced Analyzer Pro - Web UI Guide

## 🚀 Quick Start

### 1. Install Dependencies

```bash
pip install -r requirements.txt
```

### 2. Run the Web UI

```bash
streamlit run app.py
```

This opens the interactive dashboard at `http://localhost:8501`

## 📋 How to Use the UI

### 🔑 GitHub API Key (Optional)

**Q: Is GitHub API key REQUIRED?**
**A: NO - it's completely optional!**

The system works in 3 modes:

1. **📌 Demo Data** (No API key needed)
   - Run instant analysis on sample data
   - Perfect for trying it out

2. **📂 Upload JSON** (No API key needed)
   - Paste your own repository data
   - Use pre-exported GitHub data

3. **🔗 GitHub URL** (Optional API key)
   - If you have an API key → auto-fetches data from GitHub
   - If you don't → paste repository data manually

### Getting a GitHub API Key (Optional)

If you want automatic GitHub integration:

1. Go to: https://github.com/settings/tokens
2. Click "Generate new token"
3. Select scopes: `public_repo`, `read:user`
4. Copy the token
5. Paste in the UI when prompted

**Why optional?**
- You can paste repository data JSON directly
- Demo mode works without any credentials
- Upload pre-exported data from GitHub

## 📊 Dashboard Features

### Summary Tab
- Health Score gauge
- Active contributors
- Activity trend
- Sustainability metrics

### Tech Stack Tab
- Primary language
- Frameworks detected
- Databases
- DevOps tools
- Architecture type
- Language distribution chart

### Architecture Tab
- Backend patterns
- API style (REST/GraphQL)
- Scalability assessment
- Architecture improvements

### Contributors Tab
- Contributor statistics
- Bus factor analysis
- Ownership risk
- Top contributors chart

### Security Tab
- Risk level classification
- Vulnerable dependencies
- Exposed secrets detection
- Security recommendations

### Predictions Tab
- Sustainability score
- Activity predictions
- Abandonment risk assessment
- Growth projections

## 📥 Input Formats

### Mode 1: Demo Data
- Just click "Run Analysis" - no setup needed

### Mode 2: Upload JSON
```json
{
  "url": "https://github.com/owner/repo",
  "commits": [...],
  "contributors": [...],
  "pull_requests": [...],
  "issues": [...],
  "files": [...],
  "dependencies": {...},
  "readme": "..."
}
```

### Mode 3: GitHub URL + API Key
```
GitHub API Key: ghp_xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx
Repository URL: https://github.com/owner/repo
```

## 📤 Export Reports

Download your analysis in two formats:

- **📄 Markdown Report** - Beautiful formatted analysis
- **📋 JSON Report** - Raw data for integration

## 🎯 Use Cases

1. **Quick Evaluation** - Use demo mode for instant insights
2. **Team Analysis** - Upload your repo data
3. **GitHub Integration** - Use API key for live data
4. **CI/CD Pipeline** - Export JSON results
5. **Presentation** - Download markdown reports

## 🔧 Advanced Usage

### Run with Custom Port

```bash
streamlit run app.py --server.port 8080
```

### Run Headless (for CI/CD)

```bash
streamlit run app.py --logger.level=error --client.showErrorDetails=false
```

### Combine with CLI

```bash
# Export data with CLI
python -m github_analyzer.cli --input data.json --save-results results.json

# Then upload results.json in UI
```

## ❓ FAQ

**Q: Do I need GitHub API key?**
A: NO! Optional. Use demo mode or upload data.

**Q: Is my data private?**
A: YES. All analysis runs locally. No data sent to external services.

**Q: What data is required?**
A: Commits, contributors, PRs, issues. See format above.

**Q: Can I run this offline?**
A: YES! Works completely offline (no API calls by default).

**Q: How do I get repository data for upload?**
A: 
- Export from GitHub API
- Use the CLI to fetch and export
- Use the provided sample data

## 🚀 Example Workflow

```bash
# 1. Install
pip install -r requirements.txt

# 2. Run UI
streamlit run app.py

# 3. Try demo mode
# Click "Run Analysis" in web browser

# 4. Or upload your own data
# Paste JSON in text area or upload JSON file

# 5. Download report
# Export as Markdown or JSON
```

## 📞 Support

For issues or questions:
- Check the dashboard tooltips
- Review JSON format requirements
- Use demo mode to understand expected output

---

**Key Point:** GitHub API key is NOT required. The system is designed to work with or without it!
