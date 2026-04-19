import os
import json
from typing import TypedDict, Dict, Any
from langchain_openai import ChatOpenAI
from langchain_core.messages import SystemMessage, HumanMessage
from langgraph.graph import StateGraph, START, END

class AgentState(TypedDict):
    repo_url: str
    repo_data: Dict[str, Any]
    analysis_results: Dict[str, Any]
    openai_api_key: str
    insights: Dict[str, str]
    final_report: str

def analyze_architecture(state: AgentState) -> AgentState:
    llm = ChatOpenAI(model="gpt-4o", api_key=state["openai_api_key"], max_tokens=4000)
    arch_data = state["analysis_results"].get("architecture", {})
    tech_stack = state["analysis_results"].get("tech_stack", {})
    
    prompt = f"""You are a Principal Software Architect. 
Analyze the following architecture and tech stack data from a GitHub repository:
Tech Stack: {json.dumps(tech_stack, indent=2)}
Architecture: {json.dumps(arch_data, indent=2)}

DO NOT hold back. I want an EXTREMELY DEEP, quantitative, and exhaustive breakdown of the architectural patterns. 
Discuss:
1. Specific design patterns identified (e.g., MVC, Microservices, Event-Driven).
2. Data flow metrics and expected network bottlenecks.
3. Quantifiable scalability estimates (how much load can this take?).
4. Deep technical critique of the dependency structure.
Provide a highly detailed, non-summarized technical essay."""
    
    response = llm.invoke([SystemMessage(content="You are an expert system architect analyzing GitHub repositories with extreme precision."), HumanMessage(content=prompt)])
    
    insights = state.get("insights", {})
    insights["architecture_insight"] = response.content
    return {"insights": insights}

def analyze_security_health(state: AgentState) -> AgentState:
    llm = ChatOpenAI(model="gpt-4o", api_key=state["openai_api_key"], max_tokens=4000)
    security = state["analysis_results"].get("security", {})
    health = state["analysis_results"].get("health_score", {})
    
    prompt = f"""You are a Lead DevSecOps Engineer.
Analyze the following security and health metrics:
Security: {json.dumps(security, indent=2)}
Health: {json.dumps(health, indent=2)}

DO NOT hold back. I want an EXHAUSTIVE, deeply quantitative evaluation.
1. Assign perceived CVSS scores to any mentioned vulnerabilities.
2. Quantify exact risks in terms of Bus Factor and repository health trends (give percentage metrics).
3. Provide rigorous mitigation strategies step-by-step for every flaw.
4. Dive deeply into ownership risks and operational security posture.
Provide a massively detailed technical audit."""

    response = llm.invoke([SystemMessage(content="You are an expert DevSecOps engineer performing an exhaustive security audit."), HumanMessage(content=prompt)])
    
    insights = state.get("insights", {})
    insights["security_insight"] = response.content
    return {"insights": insights}

def analyze_code_deep(state: AgentState) -> AgentState:
    llm = ChatOpenAI(model="gpt-4o", api_key=state["openai_api_key"], max_tokens=6144)
    code_samples = state["repo_data"].get("code_samples", {})
    
    # Truncate total text massively to 100k, taking full advantage of modern LLM context limits
    code_text = ""
    for path, code in code_samples.items():
        code_text += f"\n--- File: {path} ---\n{code[:8000]}\n"
    
    code_text = code_text[:100000] # Limit to 100k chars for extreme depth
    
    prompt = f"""You are a Principal Code Reviewer and Lead Performance Engineer.
Thoroughly analyze the following raw code from the GitHub repository:
{code_text}

Provide an EXTREMELY DEEP, strictly quantitative, and granular qualitative analysis. Text length is not a constraint—go as deep as possible.
Include the following:
1. Exact Programming Languages, Frameworks, and versions inferred, citing specifically where they are used.
2. Provide hypothesized Big-O time and space complexity (e.g., O(N log N)) for critical algorithms you see.
3. Perform a rigorous static analysis style review: mention specific line numbers or exact functions that have optimization flaws, memory leaks, or inefficient iterations.
4. Vulnerabilities, technical debt, and architectural code smells (e.g., tight coupling, lack of abstraction).
5. A highly quantitative score breakdown out of 100 (e.g., Performance: 15/20, Readability 18/20, etc.) with strict justification.

Do not generate a generic summary. Give me a raw, highly technical multi-page engineering report."""

    response = llm.invoke([SystemMessage(content="You are a principal engineer conducting a comprehensive, highly exhaustive raw code audit."), HumanMessage(content=prompt)])
    
    insights = state.get("insights", {})
    insights["code_deep_insight"] = response.content
    return {"insights": insights}

def compile_final_report(state: AgentState) -> AgentState:
    llm = ChatOpenAI(model="gpt-4o", api_key=state["openai_api_key"], max_tokens=8192)
    
    insights = state.get("insights", {})
    
    prompt = f"""You are the Lead CyberAgent Synthesizer compiling a Master Engineering Report for a C-Level CTO.
You have been provided highly detailed raw insights from three expert sub-agents. 

Architecture Insights:
{insights.get("architecture_insight", "N/A")}

Security & Health Insights:
{insights.get("security_insight", "N/A")}

Deep Code & Feature Analysis:
{insights.get("code_deep_insight", "N/A")}

DO NOT abbreviate or truncate the report. Preserve all quantitative data, tables, and specific metric estimates. 
Generate an exhaustive Output Markdown report that weaves these insights together into a definitive, massive, 360-degree quantitative and qualitative review of the system. 
Include formatted tables for risk analysis, score breakdowns, and performance predictions."""

    response = llm.invoke([SystemMessage(content="You are a senior technical writer producing massive, highly precise engineering audits."), HumanMessage(content=prompt)])
    
    return {"final_report": response.content}

def build_repo_analysis_graph():
    graph = StateGraph(AgentState)
    
    graph.add_node("analyze_architecture", analyze_architecture)
    graph.add_node("analyze_security_health", analyze_security_health)
    graph.add_node("analyze_code_deep", analyze_code_deep)
    graph.add_node("compile_final_report", compile_final_report)
    
    graph.add_edge(START, "analyze_architecture")
    graph.add_edge("analyze_architecture", "analyze_security_health")
    graph.add_edge("analyze_security_health", "analyze_code_deep")
    graph.add_edge("analyze_code_deep", "compile_final_report")
    graph.add_edge("compile_final_report", END)
    
    return graph.compile()

def run_agent_analysis(repo_url: str, repo_data: dict, analysis_results: dict, openai_api_key: str) -> dict:
    """Entry point to run the LangGraph analysis"""
    graph = build_repo_analysis_graph()
    
    initial_state = {
        "repo_url": repo_url,
        "repo_data": repo_data,
        "analysis_results": analysis_results,
        "openai_api_key": openai_api_key,
        "insights": {},
        "final_report": ""
    }
    
    final_state = graph.invoke(initial_state)
    return {
        "insights": final_state["insights"],
        "final_report": final_state["final_report"]
    }
