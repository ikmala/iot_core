from core.state import get_state_snapshot

def get_hmi_payload():
    snapshot = get_state_snapshot()
    payload = []

    for k, v in snapshot["kolam"].items():
        payload.append({
            "kolam": k,
            **v
        })

    return payload
