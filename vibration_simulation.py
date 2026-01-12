import numpy as np

def simulate_vibration(condition):
    t = np.linspace(0, 1, 1000)

    if condition == "fan_off":
        vibration = np.zeros(1000)

    elif condition == "fan_on":
        vibration = 0.4 * np.sin(2 * np.pi * 50 * t)

    elif condition == "paper_intercepted":
        vibration = 0.6 * np.sin(2 * np.pi * 50 * t) + 0.1 * np.random.randn(1000)

    else:  # solid_object_intercepted
        vibration = 1.5 * np.sin(2 * np.pi * 50 * t) + 0.6 * np.random.randn(1000)

    return {
        "vibration_rms": float(np.sqrt(np.mean(vibration**2))),
        "vibration_variance": float(np.var(vibration))
    }
