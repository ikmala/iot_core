import time
from threading import Lock

STATE_LOCK = Lock()

STATE = {
    "kolam": {},
    "last_update": 0
}

def init_state(node_ids):
    with STATE_LOCK:
        for i in node_ids:
            STATE["kolam"][i] = {
                "ph": None,
                "temp": None,
                "ph_status": "UNKNOWN",
                "temp_status": "UNKNOWN"
            }

def update_kolam(node_id, ph, temp, ph_status, temp_status):
    with STATE_LOCK:
        STATE["kolam"][node_id] = {
            "ph": ph,
            "temp": temp,
            "ph_status": ph_status,
            "temp_status": temp_status
        }
        STATE["last_update"] = time.time()

def get_state_snapshot():
    with STATE_LOCK:
        return STATE.copy()
