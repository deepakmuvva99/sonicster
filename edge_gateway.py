from audio_processing import extract_audio_features
from mqtt_send import is_online
from vibration_simulation import simulate_vibration
from fault_detection import detect_condition
from azure_iot_send import send_to_azure
from datetime import datetime, timezone
import os
from offline_store import store_offline
import time

AUDIO_MAP = {
    "fan_off": "audio/fan_off.wav",
    "fan_on": "audio/fan_on.wav",
    "paper_intercepted": "audio/paper_intercepted.wav",
    "solid_object_intercepted": "audio/solid_object_intercepted.wav",
}

# 🔁 CONFIGURABLE VIA ENVIRONMENT VARIABLES
current_condition = os.getenv("SENSOR_CONDITION", "solid_object_intercepted")
machine_id = os.getenv("MACHINE_ID", "IND_FAN_01")

while True:
    audio_features = extract_audio_features(AUDIO_MAP[current_condition])
    vibration_features = simulate_vibration(current_condition)

    result = detect_condition(audio_features, vibration_features)

    payload = {
        "machine_id": machine_id,
        "machine_state": result["machine_state"],
        "detected_condition": result["condition"],
        "severity": result["severity"],
        "confidence": result["confidence"],
        "audio_features": audio_features,
        "vibration_features": vibration_features,
        # Use timezone-aware UTC datetime to avoid deprecation warning
        "timestamp": datetime.now(timezone.utc).isoformat(),
    }


    if is_online():
        send_to_azure(payload)
        print("✅ Online: Sent via Azure IoT Hub")
    else:
        store_offline(payload)
        print("⚠️ Offline: Stored locally")


    print(f"Edge Processing Result for {machine_id}:")
    print(payload)

    # Wait 30 seconds before next reading
    time.sleep(30)

# from mqtt_send import send_mqtt, is_online
# from audio_processing import extract_audio_features
# from offline_store import store_offline
# from vibration_simulation import simulate_vibration
# from fault_detection import detect_condition
# from datetime import datetime
# import json

# current_condition = "solid_object_intercepted"

# audio_features = extract_audio_features(f"audio/{current_condition}.wav")
# vibration_features = simulate_vibration(current_condition)
# result = detect_condition(audio_features, vibration_features)

# payload = {
#     "machine_id": "IND_FAN_01",
#     "state": result["machine_state"],
#     "condition": result["condition"],
#     "severity": result["severity"],
#     "confidence": result["confidence"],
#     "timestamp": datetime.utcnow().isoformat()
# }

# # send_mqtt(payload)
# # print("✅ Sent via MQTT:", payload)
# if is_online():
#     send_mqtt(payload)
#     print("✅ Online: Sent via MQTT")
# else:
#     store_offline(payload)
#     print("⚠️ Offline: Stored locally")
