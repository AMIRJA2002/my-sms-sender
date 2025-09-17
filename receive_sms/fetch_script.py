import time
import requests
import subprocess
import os

API_KEY = ""

HEADERS = {
    "X-API-KEY": API_KEY,
    "Content-Type": "application/json",
}

SERVER = os.environ.get("SMS_SERVER", "http://135.125.238.202:5678")
POLL_INTERVAL = 2  # seconds

def fetch_pending():
    url = f"{SERVER}/api/sms/pending/"
    try:
        r = requests.get(url, timeout=30, headers=HEADERS)
        r.raise_for_status()
        return r.json()
    except Exception as e:
        print("fetch error:", e)
        return []

def mark_sent(sms_id):
    url = f"{SERVER}/api/sms/{sms_id}/mark_sent/"
    try:
        r = requests.post(url, timeout=10)
        r.raise_for_status()
        return True
    except Exception as e:
        print("mark_sent error:", e)
        return False

def send_via_termux(number, text):
    # calls termux-sms-send from Termux environment
    try:
        subprocess.run(["termux-sms-send", "-n", number, text], check=True)
        return True
    except subprocess.CalledProcessError as e:
        print("termux send failed:", e)
        return False

def main_loop():
    while True:
        pending = fetch_pending()
        if not pending:
            time.sleep(POLL_INTERVAL)
            continue
        for item in pending:
            sms_id = item.get("id")
            number = item.get("phone_number")
            text = item.get("message") or ""
            print(f"Sending id={sms_id} to {number}: {text[:40]}...")
            ok = send_via_termux(number, text)
            if ok:
                if mark_sent(sms_id):
                    print("Marked sent:", sms_id)
                else:
                    print("Failed to mark on server:", sms_id)
            else:
                print("Failed to send SMS for id:", sms_id)
        # بلافاصله دوباره چک کن (بدون sleep) یا میتونی یک sleep کوتاه بذاری
        time.sleep(POLL_INTERVAL)

if __name__ == "__main__":
    main_loop()
