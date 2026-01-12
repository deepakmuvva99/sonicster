import paho.mqtt.client as mqtt
import json
import socket

BROKER = "test.mosquitto.org"
PORT = 1883
TOPIC = "sonicster/industrial/fan"

def is_online():
    try:
        socket.create_connection(("8.8.8.8", 53), timeout=2)
        return True
    except:
        return False

def send_mqtt(payload):
    client = mqtt.Client()
    client.connect(BROKER, PORT, 60)
    client.publish(TOPIC, json.dumps(payload))
    client.disconnect()
