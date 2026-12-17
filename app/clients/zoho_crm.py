import httpx 
import time
from app import config

_token = None
_token_expires = 0

def get_access_token():
    """Trade refresh token for 1 hr access token"""
    global _token, _token_expires
    if _token and time.time() < _token_expires -60:
        return _token
    
    response = httpx.post(f"{config.ZOHO_ACCOUNTS_URL}/oauth/v2/token",
                   data={
                       "grant_type": "refresh_token",
                       "client_id": config.ZOHO_CLIENT_ID,
                       "client_secret": config.ZOHO_CLIENT_SECRET,
                       "refresh_token": config.ZOHO_REFRESH_TOKEN,
                   },
        )
    if response.status_code!=200:
        print(response.status_code, response.text)
    response.raise_for_status()
    data = response.json()
    _token = data["access_token"]
    _token_expires = time.time() + data["expires_in"]
    return _token

def get_deals():
    """using access token to get list of Zoho CRM deals"""
    token = get_access_token()
    response = httpx.get(
        f"{config.ZOHO_API_URL}/crm/v7/Deals",
        headers={"Authorization": f"Zoho-oauthtoken {token}"},
        params = {"fields":"Deal_Name,Stage,Amount"},
    )
    response.raise_for_status()
    return response.json()["data"]

def get_deal(deal_id: str = ""):
    """fetches a deal by ID"""
    token = get_access_token()
    response = httpx.get(
            f"{config.ZOHO_API_URL}/crm/v7/Deals/{deal_id}",
            headers={"Authorization": f"Zoho-oauthtoken {token}"},
            params={"fields":"Deal_Name,Stage,Amount,Account_Name"},
        )
    response.raise_for_status()
    return response.json()["data"][0]

def get_contacts():
    token = get_access_token()
    response = httpx.get(
        f"{config.ZOHO_API_URL}/crm/v7/Contacts",
        headers = {"Authorization": f"Zoho-oauthtoken {token}"},
        params = {"fields":"First_Name,Last_Name,Account_Name"},
    )
    response.raise_for_status()
    return response.json()["data"]

if __name__ == "__main__":
    """only run if I start this directly"""
    for deal in get_deals():
        print(deal["Deal_Name"], "|", deal["Stage"], "|", deal.get("Amount"))
    get_contacts()
    for contact in get_contacts():
        print(contact["First_Name"], contact["Last_Name"], "|", contact["Account_Name"]["name"])