import { useState } from 'react';
import ReactMarkdown from 'react-markdown';
import './index.css';

function App() {
  const [repoUrl, setRepoUrl] = useState('');
  const [githubToken, setGithubToken] = useState('');
  const [openaiKey, setOpenaiKey] = useState('');
  const [loading, setLoading] = useState(false);
  const [result, setResult] = useState<any>(null);
  const [error, setError] = useState('');

  const handleAnalyze = async (e: React.FormEvent) => {
    e.preventDefault();
    setError('');

    if (!repoUrl) {
      setError('Repository URL is required');
      return;
    }

    setLoading(true);
    try {
      const response = await fetch('http://127.0.0.1:8000/api/analyze', {
        method: 'POST',
        headers: {
          'Content-Type': 'application/json',
        },
        body: JSON.stringify({
          repo_url: repoUrl,
          github_token: githubToken,
          openai_api_key: openaiKey
        }),
      });

      const data = await response.json();
      if (!response.ok) {
        throw new Error(data.detail || 'Failed to analyze repository');
      }
      setResult(data);
    } catch (err: any) {
      setError(err.message || 'An unexpected error occurred');
    } finally {
      setLoading(false);
    }
  };

  return (
    <div className="app-container">
      <header className="header">
        <h1>Github Repo Analyzer</h1>
        <p className="subtitle">Advanced GitHub Repository Analysis & Deep LLM Orchestration</p>
      </header>

      <main className="main-content">
        <section className="input-section glass-panel">
          <h2>Configure Analysis</h2>
          <form onSubmit={handleAnalyze} className="config-form">
            <div className="input-group">
              <label>GitHub Repository URL <span className="required">*</span></label>
              <input
                type="text"
                placeholder="https://github.com/owner/repo"
                value={repoUrl}
                onChange={(e) => setRepoUrl(e.target.value)}
              />
            </div>

            <div className="input-row">
              <div className="input-group">
                <label>GitHub Token (Optional, avoids rate limit)</label>
                <input
                  type="password"
                  placeholder="ghp_xxxxxxxxxxxx"
                  value={githubToken}
                  onChange={(e) => setGithubToken(e.target.value)}
                />
              </div>

              <div className="input-group">
                <label>OpenAI API Key (Optional if set in .env)</label>
                <input
                  type="password"
                  placeholder="sk-xxxxxxxxxxxx"
                  value={openaiKey}
                  onChange={(e) => setOpenaiKey(e.target.value)}
                />
              </div>
            </div>

            {error && <div className="error-message">{error}</div>}

            <button type="submit" disabled={loading} className="analyze-btn btn-glow">
              {loading ? (
                <span className="loader">Analyzing...</span>
              ) : (
                'Run Advanced Analysis'
              )}
            </button>
          </form>
        </section>

        {result && (
          <section className="results-section">
            <div className="glass-panel report-panel">
              <h2 className="gradient-text">Agent Executive Report</h2>
              <div className="markdown-content">
                <ReactMarkdown>{result.ai_final_report}</ReactMarkdown>
              </div>
            </div>

            <div className="metrics-grid">
              <div className="glass-panel metric-card">
                <h3>Health Score</h3>
                <div className="metric-value">{result.core_analysis.health_score.health_score}/100</div>
              </div>
              <div className="glass-panel metric-card">
                <h3>Primary Language</h3>
                <div className="metric-value">{result.core_analysis.tech_stack.primary_language}</div>
              </div>
              <div className="glass-panel metric-card">
                <h3>Security Risk</h3>
                <div className="metric-value alert-text">{result.core_analysis.security.risk_classification.level}</div>
              </div>
              <div className="glass-panel metric-card">
                <h3>Active Contributors</h3>
                <div className="metric-value">{result.core_analysis.contributors.active_contributors}</div>
              </div>
            </div>

            <div className="glass-panel debug-panel">
              <h3>Raw Agent Insights</h3>
              <pre>{JSON.stringify(result.ai_insights, null, 2)}</pre>
            </div>
          </section>
        )}
      </main>
    </div>
  );
}

export default App;
