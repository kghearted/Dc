import requests
import json


IPINFO_TOKEN = "17fd42d23f5946" 


DISCORD_WEBHOOK_URL = "https://discordapp.com/api/webhooks/1413710191639265360/d0oQHDfCe4pdKxpEy1GQjj4suEW6_hvU1HN-gQqUCHOIE9h6s2oRBSFvpg_BUF1Po2Xa"


TELEGRAM_BOT_TOKEN = "8556222849:AAEP1qnFyvZRUaGdIkqvIdr-YlgCLMCPeVg"
TELEGRAM_CHAT_ID = "8328768907"

def get_ip_info():
    """Fetch IP information from ipinfo.io"""
    try:
        response = requests.get(f"https://ipinfo.io/json?token={IPINFO_TOKEN}")
        response.raise_for_status()
        return response.json()
    except requests.exceptions.RequestException as e:
        print(f"Error fetching IP info: {e}")
        return None

def send_to_discord(ip_data):
    """Send IP info to Discord webhook"""
    if not DISCORD_WEBHOOK_URL:
        print("Discord webhook URL not configured")
        return False
    
    payload = {
        "username": "IP Info Bot",
        "embeds": [{
            "title": "🌐 IP Information",
            "color": 5814783,  # Blue color
            "fields": [
                {"name": "IP", "value": ip_data.get("ip", "N/A"), "inline": True},
                {"name": "City", "value": ip_data.get("city", "N/A"), "inline": True},
                {"name": "Region", "value": ip_data.get("region", "N/A"), "inline": True},
                {"name": "Country", "value": ip_data.get("country", "N/A"), "inline": True},
                {"name": "Location", "value": ip_data.get("loc", "N/A"), "inline": True},
                {"name": "ISP", "value": ip_data.get("org", "N/A"), "inline": True},
                {"name": "Postal", "value": ip_data.get("postal", "N/A"), "inline": True},
                {"name": "Timezone", "value": ip_data.get("timezone", "N/A"), "inline": True}
            ]
        }]
    }
    
    try:
        response = requests.post(DISCORD_WEBHOOK_URL, json=payload)
        return response.status_code == 204
    except requests.exceptions.RequestException as e:
        print(f"Error sending to Discord: {e}")
        return False

def send_to_telegram(ip_data):
    """Send IP info to Telegram"""
    if not TELEGRAM_BOT_TOKEN or not TELEGRAM_CHAT_ID:
        print("Telegram credentials not configured")
        return False
    
    message = (
        "🌐 *IP Information*\n\n"
        f"*IP:* `{ip_data.get('ip', 'N/A')}`\n"
        f"*City:* {ip_data.get('city', 'N/A')}\n"
        f"*Region:* {ip_data.get('region', 'N/A')}\n"
        f"*Country:* {ip_data.get('country', 'N/A')}\n"
        f"*Location:* `{ip_data.get('loc', 'N/A')}`\n"
        f"*ISP:* {ip_data.get('org', 'N/A')}\n"
        f"*Postal:* {ip_data.get('postal', 'N/A')}\n"
        f"*Timezone:* {ip_data.get('timezone', 'N/A')}"
    )
    
    url = f"https://api.telegram.org/bot{TELEGRAM_BOT_TOKEN}/sendMessage"
    payload = {
        "chat_id": TELEGRAM_CHAT_ID,
        "text": message,
        "parse_mode": "Markdown"
    }
    
    try:
        response = requests.post(url, json=payload)
        return response.status_code == 200
    except requests.exceptions.RequestException as e:
        print(f"Error sending to Telegram: {e}")
        return False

def main():
    ip_data = get_ip_info()
    if not ip_data:
        print("Failed to get IP information")
        return
    
    print("IP information retrieved successfully")
    
    if DISCORD_WEBHOOK_URL:
        if send_to_discord(ip_data):
            print("Sent to Discord successfully")
        else:
            print("Failed to send to Discord")
    
    if TELEGRAM_BOT_TOKEN and TELEGRAM_CHAT_ID:
        if send_to_telegram(ip_data):
            print("Sent to Telegram successfully")
        else:
            print("Failed to send to Telegram")

if __name__ == "__main__":
    main()
