import httpx
from app import config

def send_message(text: str):
    """Posts message to the #deals-won Slack channel"""
    response = httpx.post(config.SLACK_WEBHOOK_URL,
                          json={"text": text})
    response.raise_for_status()