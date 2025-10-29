import requests
import os
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

WHATSAPP_TOKEN = os.getenv("WHATSAPP_TOKEN")
PHONE_NUMBER_ID = os.getenv("PHONE_NUMBER_ID")
ADMIN_PHONE = os.getenv("ADMIN_PHONE")

def send_whatsapp_alert(message):
    """Send WhatsApp message using official Meta Cloud API"""
    url = f"https://graph.facebook.com/v20.0/{PHONE_NUMBER_ID}/messages"
    headers = {
        "Authorization": f"Bearer {WHATSAPP_TOKEN}",
        "Content-Type": "application/json"
    }
    data = {
        "messaging_product": "whatsapp",
        "to": ADMIN_PHONE,
        "type": "text",
        "text": {"body": message}
    }

    try:
        response = requests.post(url, headers=headers, json=data)
        if response.status_code == 200:
            print("✅ WhatsApp alert sent successfully!")
        else:
            print("❌ Error sending alert:", response.text)
    except Exception as e:
        print("❌ Exception while sending WhatsApp alert:", e)