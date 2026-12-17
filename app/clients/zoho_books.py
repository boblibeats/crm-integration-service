import httpx
from app import config
from app.clients.zoho_crm import get_access_token

BOOKS_URL = f"{config.ZOHO_API_URL}/books/v3"

def _headers():
    """OAuth"""
    return {"Authorization": f"Zoho-oauthtoken {get_access_token()}"}

def find_or_create_customer(name: str):
    """Return the Books customer ID for this name, creating the customer if needed."""
    response = httpx.get(
        f"{BOOKS_URL}/contacts",
        headers=_headers(),
        params={"organization_id": config.ZOHO_BOOKS_ORG_ID, "contact_name": name},
    )
    response.raise_for_status()
    contacts = response.json()["contacts"]

    if contacts:
        return contacts[0]["contact_id"]

    response = httpx.post(
        f"{BOOKS_URL}/contacts",
        headers=_headers(),
        params={"organization_id": config.ZOHO_BOOKS_ORG_ID},
        json={"contact_name": name},
    )
    response.raise_for_status()
    return response.json()["contact"]["contact_id"]

def create_invoice(customer_id: str, item_name: str, amount: float):
    response = httpx.post(
        f"{BOOKS_URL}/invoices",
        headers=_headers(),
        params={"organization_id": config.ZOHO_BOOKS_ORG_ID},
        json={
            "customer_id": customer_id,
            "line_items": [{"name": item_name, "rate": amount, "quantity": 1}]
            }
    )
    response.raise_for_status()
    invoice = response.json()["invoice"]
    link = f"https://books.zoho.com/app/{config.ZOHO_BOOKS_ORG_ID}#/invoices/{invoice['invoice_id']}"
    return invoice["invoice_number"], link