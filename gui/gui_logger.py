import tkinter as tk
import psutil
import socket
import requests
import getpass
from datetime import datetime

def fetch_system_info():
    cpu = psutil.cpu_percent(interval=0.1)
    ram = psutil.virtual_memory().percent
    battery = psutil.sensors_battery()
    battery_percent = f"{battery.percent}%" if battery else "N/A"

    return {
        "cpu": cpu,
        "ram": ram,
        "battery": battery_percent
    }

def update_labels():
    data = fetch_system_info()
    cpu_label.config(text=f"CPU Usage: {data['cpu']}%")
    ram_label.config(text=f"RAM Usage: {data['ram']}%")
    battery_label.config(text=f"Battery: {data['battery']}")
    timestamp_label.config(text=f"Last Checked: {datetime.now().strftime('%H:%M:%S')}")

def send_log():
    data = fetch_system_info()
    device_id = socket.gethostname()
    username = getpass.getuser()
    payload = {
        "device_id": device_id,
        "username": username,
        "cpu_usage": data['cpu'],
        "ram_usage": data['ram'],
        "battery": data['battery']
    }

    try:
        res = requests.post("http://localhost:8000/logs", json=payload)
        response = res.json()
        response_label.config(text=f"✅ Sent! Log ID: {response.get('log_id', 'N/A')}")
    except Exception as e:
        response_label.config(text=f"❌ Failed to send: {str(e)}",fg="red")

# GUI Setup
root = tk.Tk()
root.title("Ajoy's System Support Tool")
root.geometry("500x500")

title = tk.Label(root, text="System Health Monitor", font=("Helvetica", 16, "bold"))
title.pack(pady=50)

cpu_label = tk.Label(root, text="CPU Usage: ", font=("Helvetica", 12))
cpu_label.pack()

ram_label = tk.Label(root, text="RAM Usage: ", font=("Helvetica", 12))
ram_label.pack()

battery_label = tk.Label(root, text="Battery: ", font=("Helvetica", 12))
battery_label.pack()

timestamp_label = tk.Label(root, text="Last Checked: --", font=("Helvetica", 10, "italic"))
timestamp_label.pack(pady=5)

refresh_button = tk.Button(root, text="🔄 Refresh Info", command=update_labels)
refresh_button.pack(pady=5)

send_button = tk.Button(root, text="📤 Send Log to Server", command=send_log)
send_button.pack(pady=5)

response_label = tk.Label(root, text="", font=("Helvetica", 10), fg="green")
response_label.pack(pady=25)

update_labels()  # Initial info load
root.mainloop()
