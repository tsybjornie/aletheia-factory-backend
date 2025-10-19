from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
import random

# ───────────────────────────────────────────────
# 🚀 Aletheia Factory Backend — v0.35 Live Engine
# Unified for InvoiceIQ / SupportLoop / AdSyncHub / BizBridge
# ───────────────────────────────────────────────

app = FastAPI(
    title="Aletheia Factory Backend",
    description="Autonomous SaaS Factory Engine — Live Data Mode",
    version="0.35"
)

# ───────────────  Allow Local Frontend Access  ───────────────
origins = [
    "http://localhost:5173",
    "http://localhost:5174",
    "http://127.0.0.1:5173",
    "http://127.0.0.1:5174",
]

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# ───────────────  Core System Routes  ───────────────

@app.get("/")
def root():
    return {
        "status": "online",
        "message": "Aletheia Factory backend is live!",
        "mode": "live"
    }

@app.get("/status")
def status():
    return {"status": "online", "ping": "pong"}

# ───────────────  Metrics Endpoints  ───────────────

# 📊 InvoiceIQ – invoice analytics
@app.get("/metrics/invoiceiq")
def invoiceiq_metrics():
    data = [
        {"day": "Mon", "invoices": random.randint(10, 30)},
        {"day": "Tue", "invoices": random.randint(10, 30)},
        {"day": "Wed", "invoices": random.randint(10, 30)},
        {"day": "Thu", "invoices": random.randint(10, 30)},
        {"day": "Fri", "invoices": random.randint(10, 30)},
    ]
    return {"data": data}

# 🧰 SupportLoop – support tickets per day
@app.get("/metrics/supportloop")
def supportloop_metrics():
    data = [
        {"day": "Mon", "tickets": random.randint(5, 25), "resolved": random.randint(1, 20)},
        {"day": "Tue", "tickets": random.randint(5, 25), "resolved": random.randint(1, 20)},
        {"day": "Wed", "tickets": random.randint(5, 25), "resolved": random.randint(1, 20)},
        {"day": "Thu", "tickets": random.randint(5, 25), "resolved": random.randint(1, 20)},
        {"day": "Fri", "tickets": random.randint(5, 25), "resolved": random.randint(1, 20)},
    ]
    return {"data": data}

# 📈 AdSyncHub – ad performance metrics
@app.get("/metrics/adsynchub")
def adsynchub_metrics():
    data = [
        {"day": "Mon", "clicks": random.randint(100, 400), "conversions": random.randint(5, 30)},
        {"day": "Tue", "clicks": random.randint(100, 400), "conversions": random.randint(5, 30)},
        {"day": "Wed", "clicks": random.randint(100, 400), "conversions": random.randint(5, 30)},
        {"day": "Thu", "clicks": random.randint(100, 400), "conversions": random.randint(5, 30)},
        {"day": "Fri", "clicks": random.randint(100, 400), "conversions": random.randint(5, 30)},
    ]
    return {"data": data}

# 🤝 BizBridge – workflow automations summary
@app.get("/metrics/bizbridge")
def bizbridge_metrics():
    data = [
        {"type": "Automations", "count": random.randint(3, 10)},
        {"type": "Integrations", "count": random.randint(1, 5)},
        {"type": "Leads Synced", "count": random.randint(5, 15)},
    ]
    return {"data": data}

# ───────────────  End of File  ───────────────
# Run manually:
#   uvicorn factory_main:app --reload
# Visit:
#   http://127.0.0.1:8000/status
#   http://127.0.0.1:8000/metrics/invoiceiq
# ─────────────────────────────────────────────
