import json
import os

FILE = os.getenv("OFFLINE_STORAGE_FILE", "offline_telemetry.json")

def store_offline(payload):
    with open(FILE, "a") as f:
        f.write(json.dumps(payload) + "\n")
