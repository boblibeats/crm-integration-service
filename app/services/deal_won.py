from app.clients import zoho_crm,slack

def handle_deal_won(deal_id):
    """Everything that should happen when a deal is won"""
    deal = zoho_crm.get_deal(deal_id)

    name = deal["Deal_Name"]
    amount = deal.get("Amount") or 0

    slack.send_message(f"*Deal won:* {name} - ${amount:,.2f}")
