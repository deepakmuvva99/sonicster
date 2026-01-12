def detect_condition(audio_features, vibration_features):
    rms = audio_features["rms_mean"]
    zcr = audio_features["zcr_mean"]
    vib = vibration_features["vibration_rms"]

    if rms < 0.005:
        return {
            "machine_state": "OFF",
            "condition": "Fan Off",
            "severity": "None",
            "confidence": 0.98
        }

    if rms < 0.03 and vib < 0.6:
        return {
            "machine_state": "ON",
            "condition": "Normal Operation",
            "severity": "Low",
            "confidence": 0.94
        }

    if rms < 0.06 and zcr > 0.1:
        return {
            "machine_state": "ON",
            "condition": "Paper Intercepted",
            "severity": "Medium",
            "confidence": 0.91
        }

    return {
        "machine_state": "ON",
        "condition": "Solid Object Intercepted",
        "severity": "Critical",
        "confidence": 0.96
    }
