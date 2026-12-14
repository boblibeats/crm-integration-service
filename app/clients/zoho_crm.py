import httpx 
from app import config
def get_access_token():
    """Trade refresh token for 1 hr access token"""
    response = httpx.post(f"{config.ZOHO_ACCOUNTS_URL}/oauth/v2/token",
                   params={
                       "grant_type": "refresh_token",
                       "client_id": config.ZOHO_CLIENT_ID,
                       "client_secret": config.ZOHO_CLIENT_SECRET,
                       "refresh_token": config.ZOHO_REFRESH_TOKEN,
                   },
        )
    response.raise_for_status()
    return response.json()["access_token"]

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

if __name__ == "__main__":
    for deal in get_deals():
        print(deal["Deal_Name"], "|", deal["Stage"], "|", deal.get("Amount"))