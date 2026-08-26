from fastapi import FastAPI

from routes.ussd import router as ussd_router
from routes.sms import router as sms_router

app = FastAPI(title="Azure USSD SMS Gateway")

app.include_router(ussd_router)

app.include_router(sms_router)


@app.get("/")
def home():
    return {
        "status": "running",
        "message": "Azure SMS/USSD Gateway"
    }

@app.get("/health")
def health():
    return {
        "status": "healthy"
    }