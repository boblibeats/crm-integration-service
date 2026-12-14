import httpx
from app import config

code = input("Paste grant code from Zoho: ").strip()

response = httpx.post(
    f"{config.ZOHO_ACCOUNTS_URL}/oauth/v2/token", params={
        "grant_type": "authorization_code",
        "client_id": config.ZOHO_CLIENT_ID,
        "client_secret": config.ZOHO_CLIENT_SECRET,
        "code": code,
    },
)
print(response.json())