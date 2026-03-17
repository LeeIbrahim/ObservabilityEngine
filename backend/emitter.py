import requests
import time

BACKEND_URL = "http://backend:8000/publish"

def emit_event(node_name, status, metadata):
    payload = {
        "id": f"node_{int(time.time())}",
        "node": node_name,
        "status": status,
        "value": metadata
    }
    try:
        response = requests.post(BACKEND_URL, json=payload)
        return response.status_code
    except Exception as e:
        print(f"Error: {e}")
        return None

def research_node(state):
    current_science = state.get("science", 0)
    new_science = current_science + 100

    emit_event(
        node_name="Research_Phase",
        status="completed",
        metadata={"spt": new_science, "target": 300}
    )