import json
from collections import defaultdict
from datetime import datetime, timedelta

def load_events(log_file="audit_events.jsonl"):
    events = []
    with open(log_file, "r") as f:
        for line in f:
            events.append(json.loads(line))
    return events

def correlate_alerts(events, threshold=3, window_minutes=5):
    """Correlate events into alerts based on agent_id and decision."""
    alerts = []
    grouped = defaultdict(list)
    
    for e in events:
        if e["decision"] == "BLOCK":
            agent = e["agent_id"]
            ts = datetime.fromisoformat(e["timestamp"].replace("Z", "+00:00"))
            grouped[agent].append((ts, e))
    
    for agent, items in grouped.items():
        items.sort(key=lambda x: x[0])
        for i in range(len(items)):
            window_start = items[i][0]
            window_end = window_start + timedelta(minutes=window_minutes)
            window_items = [it for it in items if window_start <= it[0] <= window_end]
            if len(window_items) >= threshold:
                alerts.append({
                    "alert_id": f"ALERT-{agent}-{window_start.isoformat()}",
                    "agent_id": agent,
                    "trigger": f"{len(window_items)} blocks in {window_minutes} min",
                    "events": [it[1] for it in window_items],
                    "severity": "HIGH" if len(window_items) >= 5 else "MEDIUM"
                })
    return alerts