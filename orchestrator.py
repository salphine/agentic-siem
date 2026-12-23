from src.ingestion import load_events, correlate_alerts
from src.triage_agent import triage_alert
import json
from datetime import datetime

def run_siem():
    events = load_events()
    alerts = correlate_alerts(events, threshold=2, window_minutes=10)
    
    print(f"Loaded {len(events)} events. Correlated {len(alerts)} alerts.\n")
    
    audit_results = []
    for alert in alerts:
        print(f"--- TRIAGING: {alert['alert_id']} ---")
        decision = triage_alert(alert)
        print(f"AI Triage Decision: {decision}\n")
        
        audit_results.append({
            "alert_id": alert["alert_id"],
            "agent_id": alert["agent_id"],
            "severity": alert["severity"],
            "ai_decision": decision,
            "timestamp": datetime.utcnow().isoformat() + "Z"
        })
    
    with open("triage_audit.jsonl", "w") as f:
        for r in audit_results:
            f.write(json.dumps(r) + "\n")
    
    print(f"Audit written to triage_audit.jsonl ({len(audit_results)} records)")

if __name__ == "__main__":
    run_siem()