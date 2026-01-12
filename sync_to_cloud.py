from mqtt_send import send_mqtt
import json
import os

FILE = "offline_telemetry.json"

def sync_data():
    if not os.path.exists(FILE):
        print("No offline data to sync")
        return

    with open(FILE, "r") as f:
        lines = f.readlines()

    for line in lines:
        send_mqtt(json.loads(line))

    os.remove(FILE)
    print("✅ Offline data synced")
