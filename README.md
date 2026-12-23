Here is the **final, perfectly formatted README** with all 8 screenshots placed in their correct logical sections. Copy this entire block and paste it into your GitHub `README.md` file.

***

```markdown
# Agentic SIEM & SecOps Pipeline: AI-Driven Triage

## 📌 Executive Summary
Traditional SIEMs cannot triage AI-specific alerts. This project implements an **agentic SIEM pipeline** where an AI agent acts as the SOC analyst. It ingests audit logs from the Agentic Threat Hunting Proxy (Project 6), correlates them into alerts, and uses a LangChain agent to triage—querying history, mapping to MITRE ATLAS, and deciding whether to escalate to human review or trigger a Kill Switch.

## 🏗️ System Architecture

```mermaid
graph TD
    A[audit_events.jsonl] --> B(SIEM Ingestion)
    B --> C{Alert Correlation}
    C --> D[AI Triage Agent]
    D -->|Query History| E[Historical Logs]
    D -->|Map ATLAS| F[MITRE ATLAS]
    D -->|Escalate| G[Human-in-the-Loop]
    G --> H[Kill Switch]
    D --> I[triage_audit.jsonl]
```

**The Triage Pipeline:**
1. **SIEM Ingestion:** Reads `audit_events.jsonl` and correlates BLOCK events from the same agent within a time window into a single high-severity alert.
2. **AI Triage Agent:** A LangChain agent (Ollama/Llama 3.2) receives the alert and uses tools to:
   - Query historical logs for the agent
   - Map the attack to MITRE ATLAS
   - Decide whether to escalate (ESCALATE) or monitor (MONITOR)
3. **Human-in-the-Loop (HITL):** High-impact actions (Kill Switch) require human approval. The agent returns `PENDING_APPROVAL` instead of auto-revoking.
4. **Audit Trail:** Every triage decision is logged to `triage_audit.jsonl` for compliance.

## 💻 Technical Stack & Architecture

**Project Structure:**
```
agentic-siem/
├── src/
│   ├── __init__.py
│   ├── ingestion.py       # Event loading + correlation
│   ├── triage_agent.py    # LangChain agent with tools
│   └── orchestrator.py    # Pipeline orchestrator
├── scripts/
│   └── __init__.py
├── audit_events.jsonl     # Input logs (from Project 6)
├── triage_audit.jsonl     # Generated audit trail
└── requirements.txt
```

<img width="1366" height="361" alt="Project Structure" src="https://github.com/user-attachments/assets/dce0275e-a0e2-4668-a441-a818bfc3967d" />

**AI Triage Agent (LangChain):**
<img width="1366" height="709" alt="AI Triage Agent" src="https://github.com/user-attachments/assets/3d5561d1-c471-42b5-bcdf-4de165cc2e79" />

**SIEM Ingestion (Event Correlation):**
<img width="1366" height="692" alt="SIEM Ingestion" src="https://github.com/user-attachments/assets/e04ecc14-3a78-4697-afc2-4b08d0635816" />

**Orchestrator (Pipeline Flow):**
<img width="1365" height="721" alt="Orchestrator" src="https://github.com/user-attachments/assets/375543aa-2007-4286-9b43-071fa0b1865d" />

**Dependencies:**
<img width="1359" height="120" alt="Dependencies" src="https://github.com/user-attachments/assets/6f4e0641-a5ae-43a2-bf28-ffaa9f49f0c2" />

## 📥 Input Data

The SIEM ingests audit events from the Agentic Threat Hunting Proxy (Project 6). These include `ALLOW` and `BLOCK` events with risk tiers, MITRE ATLAS mappings, and timestamps.

<img width="1366" height="165" alt="Input Data - BLOCK Events" src="https://github.com/user-attachments/assets/b9b1e164-137d-4e77-b452-98983be06cfb" />

## 🧪 Evidence

### 1. SIEM Ingestion & Correlation
*The orchestrator loaded 10 events and correlated 2 alerts from the BLOCK events.*

<img width="1366" height="365" alt="Orchestrator Output" src="https://github.com/user-attachments/assets/1b51ea9b-bc54-4bf8-ba87-b8058971e074" />

### 2. AI Triage Decision
*The AI agent returned a JSON decision with ESCALATE and reasoning.*

<img width="1366" height="721" alt="AI Triage Decision" src="https://github.com/user-attachments/assets/8da1d0b4-393c-453d-8147-38fa293f5b8b" />

### 3. Audit Trail
*The `triage_audit.jsonl` file contains structured records of every triage decision.*

*(Insert Screenshot of `type triage_audit.jsonl` here if not already covered)*

## 🎯 Senior-Level Features

### 1. Event Correlation
- Correlates multiple BLOCK events from the same agent within a 5-minute window into a single high-severity alert.

### 2. AI Triage Agent
- Uses LangChain with Ollama (Llama 3.2).
- Tools: Query History, Map to MITRE ATLAS, Trigger Kill Switch (HITL).

### 3. Human-in-the-Loop
- High-impact actions (Kill Switch) require human approval. The agent returns `PENDING_APPROVAL`.

### 4. Audit Trail
- Every triage decision is logged to `triage_audit.jsonl` for compliance.

## 🚀 How to Run
1. `pip install langchain langchain-ollama fastapi uvicorn pandas`
2. Copy `audit_events.jsonl` from the Agentic Threat Hunting project.
3. Run: `set PYTHONPATH=. && python src\orchestrator.py`
4. View audit trail: `type triage_audit.jsonl`

## 🎯 Senior-Level Skills Demonstrated
- **Agentic SIEM:** AI-driven alert triage (a top requirement in senior AI Security roles)
- **Event Correlation:** Time-window correlation for AI-specific alerts
- **AI Agent Security:** The triage agent is itself secured with HITL and audit logging
- **Threat Framework Mapping:** MITRE ATLAS integration
- **SIEM-Ready Audit:** Structured JSONL output for compliance

---
*Conducted by Salphine Chemos as part of an AI Security Engineering portfolio.*
```
