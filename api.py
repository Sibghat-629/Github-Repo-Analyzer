from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
import uvicorn
import logging
import os
import sys

# Force UTF-8 for terminal logging on Windows to prevent Emoji crashes
if sys.stdout and hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8')
if sys.stderr and hasattr(sys.stderr, 'reconfigure'):
    sys.stderr.reconfigure(encoding='utf-8')

from dotenv import load_dotenv

load_dotenv()

from fetch_github_data import GitHubDataFetcher
from github_analyzer.analyzer import GitHubAdvancedAnalyzer
from agent_orchestrator import run_agent_analysis

# Setup logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

app = FastAPI(title="GitHub Advanced Analyzer - AI Powered API")

# Setup CORS for the React frontend
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Adjust this in production
    allow_methods=["*"],
    allow_headers=["*"],
)

class AnalysisRequest(BaseModel):
    repo_url: str
    github_token: str = ""
    openai_api_key: str

@app.post("/api/analyze")
async def analyze_repo(request: AnalysisRequest):
    logger.info(f"Received request to analyze {request.repo_url}")
    
    # Fallback to .env file if key is missing in UI
    openai_key = request.openai_api_key or os.environ.get("OPENAI_API_KEY", "")
    github_key = request.github_token or os.environ.get("GITHUB_TOKEN", "")
    
    if not openai_key or openai_key == "your_openai_api_key_here":
        raise HTTPException(status_code=400, detail="OpenAI API Key is required for Deep AI Analysis. Provide it in the UI or in the .env file.")

    try:
        # Step 1: Fetch Data from GitHub
        logger.info("Fetching data from GitHub...")
        fetcher = GitHubDataFetcher(api_key=github_key if github_key else None)
        repo_data = fetcher.fetch_from_github(request.repo_url)

        
        if not repo_data:
            raise HTTPException(status_code=400, detail="Failed to fetch repository data. Ensure the URL and Token are valid.")
            
        # Step 2: Run Core Statistical Analysis
        logger.info("Running Advanced GitHub Analyzer Core...")
        analyzer = GitHubAdvancedAnalyzer()
        core_results = analyzer.analyze(repo_data)
        
        # Step 3: Run AI Agent Orchestration (LangGraph to synthesize Deep Analysis)
        logger.info("Running LangGraph Agent Orchestrator...")
        ai_results = run_agent_analysis(
            repo_url=request.repo_url,
            repo_data=repo_data,
            analysis_results=core_results,
            openai_api_key=openai_key
        )
        
        return {
            "status": "success",
            "repo_url": request.repo_url,
            "core_analysis": core_results,
            "ai_insights": ai_results["insights"],
            "ai_final_report": ai_results["final_report"]
        }

    except Exception as e:
        logger.error(f"Error during analysis: {str(e)}")
        raise HTTPException(status_code=500, detail=str(e))

if __name__ == "__main__":
    uvicorn.run("api:app", host="0.0.0.0", port=8000, reload=True)
