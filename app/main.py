import secrets 
from fastapi import FastAPI, HTTPException, Request
from app import config
from app.services.deal_won import handle_deal_won

app = FastAPI()

@app.get("/")
def health_check():
    """checks that service is running"""
    return {"status": "ok"}

@app.post("/webhooks/zoho/deal-won")
async def deal_won(request: Request):
    """endpoint for Closed Won Zoho CRM deals"""

    #read data either as JSON or form
    if request.headers.get("content-type", "").startswith("application/json"):
        payload = await request.json()
    else:
        payload = dict(await request.form())

    #find token, check body first and then URL
    token = payload.pop("token", None) or request.query_params.get("token", "")

    #check for correct token at constant time comparison
    if not secrets.compare_digest(token, config.WEBHOOK_TOKEN or ""):
        raise HTTPException(status_code=401, detail="Invalid token")

    print("Received webhook", payload)
    handle_deal_won(payload["deal_id"])
    return {"receieved": True}