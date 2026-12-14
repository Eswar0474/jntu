import os
import requests
import urllib3

urllib3.disable_warnings(urllib3.exceptions.InsecureRequestWarning)

URL = "https://jntuaebranchpayment.in/originaldegree/"
BOT_TOKEN = os.environ.get("BOT_TOKEN")
CHAT_ID = os.environ.get("CHAT_ID")

HEADERS = {
    "User-Agent": (
        "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
        "AppleWebKit/537.36 (KHTML, like Gecko) "
        "Chrome/120.0.0.0 Safari/537.36"
    )
}

def send_telegram_message(text):
    if not BOT_TOKEN or not CHAT_ID:
        raise RuntimeError("Missing BOT_TOKEN or CHAT_ID in GitHub Secrets.")
    api_url = f"https://api.telegram.org/bot{BOT_TOKEN}/sendMessage"
    resp = requests.post(
        api_url,
        data={"chat_id": CHAT_ID, "text": text},
        timeout=10,
    )
    if not resp.ok:
        raise RuntimeError(f"Telegram API error ({resp.status_code}): {resp.text}")

def main():
    # Step 1: Check the target website only
    try:
        response = requests.get(URL, headers=HEADERS, timeout=20, verify=False)
    except requests.RequestException as e:
        print(f"Portal unreachable: {e}")
        return

    print(f"Portal HTTP status: {response.status_code} | Content length: {len(response.text)} bytes")

    # Step 2: Send Telegram alert outside the portal's try/except
    if response.status_code == 200:
        send_telegram_message(f"✅ JNTUA OD Portal is UP (Status: 200)\n{URL}")
        print("Telegram alert sent successfully.")
    else:
        print("Non-200 status. No Telegram alert sent.")

if __name__ == "__main__":
    main()
