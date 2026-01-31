from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from core.state import get_state_snapshot

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/data")
def get_data():
    snapshot = get_state_snapshot()
    return [
        {"kolam": k, **v}
        for k, v in snapshot["kolam"].items()
    ]
