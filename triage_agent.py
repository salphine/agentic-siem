from langchain_core.tools import Tool
from langchain.agents import create_agent
from langchain_ollama import ChatOllama
import json

# Tool 1: Query historical logs
def query_history(agent_id: str):
    with open("audit_events.jsonl") as f:
        events = [json.loads(line) for line in f]
    agent_events = [e for e in events if e["agent_id"] == agent_id]
    return f"Found {len(agent_events)} events for {agent_id}. Risk tiers: {[e['risk_tier'] for e in agent_events]}"

# Tool 2: Map to MITRE ATLAS
def map_atlas(technique_id: str):
    atlas = {
        "AML.T0053": "AI Agent Tool Invocation",
        "AML.T0051": "LLM Prompt Injection",
        "AML.T0048": "AI Service Exfiltration"
    }
    return atlas.get(technique_id, "Unknown technique")

# Tool 3: Trigger Kill Switch (HITL placeholder)
def trigger_kill_switch(agent_id: str):
    return f"PENDING_APPROVAL: Kill switch for {agent_id} requires human approval."

tools = [
    Tool(name="Query_History", func=query_history, description="Query historical logs for an agent."),
    Tool(name="Map_ATLAS", func=map_atlas, description="Map a technique to MITRE ATLAS."),
    Tool(name="Trigger_Kill_Switch", func=trigger_kill_switch, description="Trigger the kill switch for an agent.")
]

llm = ChatOllama(model="llama3.2")
triage_agent = create_agent(llm, tools)

def triage_alert(alert: dict):
    prompt = f"""
    You are an AI Security SOC Analyst. Triage the following alert:
    
    Alert ID: {alert['alert_id']}
    Agent ID: {alert['agent_id']}
    Trigger: {alert['trigger']}
    Severity: {alert['severity']}
    
    1. Query historical logs for this agent.
    2. Map the attack to MITRE ATLAS.
    3. Decide if the agent should be revoked (Kill Switch).
    4. Return a JSON with: decision (ESCALATE or MONITOR), reasoning, and mitre_atlas.
    """
    response = triage_agent.invoke({"messages": [{"role": "user", "content": prompt}]})
    return response["messages"][-1].content