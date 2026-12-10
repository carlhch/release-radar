import requests
import os
from dotenv import load_dotenv

load_dotenv()

NTFY_TOPIC = os.getenv("NTFY_TOPIC")

if not NTFY_TOPIC:
    raise RuntimeError("NTFY_TOPIC is not set")

def send_notification(title, message):

    response = requests.post(f"https://ntfy.sh/{NTFY_TOPIC}", data=message.encode("utf-8"), headers={"Title": title}, timeout=10)
    response.raise_for_status()
