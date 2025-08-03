import psutil
import requests
import time
from datetime import datetime
# System info
def send_log():
    device_id = "ajoy-pc"
    cpu_usage = psutil.cpu_percent(interval=0.1)
    ram_usage = psutil.virtual_memory().percent

    # Battery check
    battery_info = psutil.sensors_battery()
    battery_percent = f"{battery_info.percent}%" if battery_info else "N/A"

    # Payload
    payload = {
        "device_id": device_id,
        "cpu_usage": cpu_usage,
        "ram_usage": ram_usage,
        "battery": battery_percent
    }
    print(f"[{datetime.now()}] sending log:", payload)

    # Send to API
    try:
        res = requests.post("http://localhost:8000/logs", json=payload)
        print("✅ Sent log:", res.json())
    except Exception as e:
        print("❌ Error:", e)

while True:
    send_log()
    time.sleep(60)