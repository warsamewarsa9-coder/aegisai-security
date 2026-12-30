from contextlib import asynccontextmanager
from fastapi import FastAPI
from pydantic import BaseModel, Field

from backend.db import get_recent_scans, init_db, log_scan


@asynccontextmanager
async def lifespan(app: FastAPI):
    init_db()
    yield


app = FastAPI(
    title="AegisAI Security API",
    version="0.1.0",
    description="Free, open-source threat and data-leak early warning API.",
    lifespan=lifespan,
)


class ScanRequest(BaseModel):
    content: str = Field(..., min_length=1, max_length=5000)
    channel: str = Field(default="general")  # sms, url, network, wireless, telecom


@app.get("/health")
def health():
    return {"status": "ok", "edition": "free"}


@app.post("/scan")
def scan_threat(req: ScanRequest):
    text = req.content.lower()
    signals = []

    if "http://" in text or ("verify" in text and "account" in text):
        signals.append("phishing_link_or_credential_prompt")
    if any(k in text for k in ("otp", "sim", "pin", "port-out", "pac")):
        signals.append("auth_or_telecom_sim_keyword")
    if any(k in text for k in ("open wifi", "unencrypted", "arp", "sniff")):
        signals.append("wireless_or_network_exposure")
    if any(k in text for k in ("api_key", "secret_key", "password=", "token=")):
        signals.append("possible_credential_leak")

    if len(signals) >= 2:
        risk = "high"
    elif len(signals) == 1:
        risk = "medium"
    else:
        risk = "low"

    scan_id = log_scan(channel=req.channel, risk=risk, signals=signals)

    return {
        "scan_id": scan_id,
        "channel": req.channel,
        "risk": risk,
        "signals": signals,
        "edition": "free",
    }


@app.get("/history")
def history(limit: int = 20):
    return {"items": get_recent_scans(limit=min(limit, 100))}
