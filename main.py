

import os
import json
import urllib.request
import urllib.error
import urllib.parse

BOT_TOKEN = os.environ.get("TELEGRAM_BOT_TOKEN")
CHAT_ID = os.environ.get("TELEGRAM_CHAT_ID")

if not BOT_TOKEN:
    raise RuntimeError("Lipsește secretul TELEGRAM_BOT_TOKEN")

if not CHAT_ID:
    raise RuntimeError("Lipsește secretul TELEGRAM_CHAT_ID")

def send_message():
    url = f"https://api.telegram.org/bot{BOT_TOKEN}/sendMessage"

    data = urllib.parse.urlencode({
        "chat_id": CHAT_ID,
        "text": "Vinted Deal Hunter este conectat!"
    }).encode()

    request = urllib.request.Request(url, data=data)

    try:
        with urllib.request.urlopen(request) as response:
            result = json.loads(response.read())
            print("Telegram response:", result)
            if not result.get("ok"):
                raise RuntimeError("Telegram a respins mesajul")
    except urllib.error.HTTPError as error:
        print("Telegram HTTP error:", error.code)
        print(error.read().decode())
        raise

if __name__ == "__main__":
    send_message()
