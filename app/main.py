import secrets 
from fastapi import FastAPI, HTTPException, Request
from app import config

app = FastAPI()

@app.get("/")
def health_check():
    """checks that service is running"""
    return {"status": "ok"}

@app.post("/webhooks/zoho/deal-won")
async def deal_won(request: Request, token: str = ""):
    """endpoint for Closed Won Zoho CRM deals"""
    #check for correct token at constant time comparison
    print("Content-Type:", request.headers.get("content-type"))
    print("Payload keys:", list(payload.keys()))
    print("Token received:", bool(token), "| Server token set:", bool(config.WEBHOOK_TOKEN))
    if not secrets.compare_digest(token, config.WEBHOOK_TOKEN or ""):
        raise HTTPException(status_code=401, detail="Invalid token")

    #read data either as JSON or form
    if request.headers.get("content-type", "").startswith("application/json"):
        payload = await request.json()
    else:
        payload = dict(await request.form())

    print("Received webhook", payload)
    return {"receieved": True}