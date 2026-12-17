from app.clients import zoho_crm,slack, zoho_books

def handle_deal_won(deal_id):
    """Everything that should happen when a deal is won"""
    deal = zoho_crm.get_deal(deal_id)

    name = deal["Deal_Name"]
    amount = deal.get("Amount") or 0
    account = deal.get("Account_Name") or {}
    customer_name = account.get("name") or name

    customer_id = zoho_books.find_or_create_customer(customer_name)
    invoice = zoho_books.create_invoice(customer_id, name, amount)

    slack.send_message(f"*Deal won:* {name} - ${amount:,.2f} : Invoice {invoice}")
