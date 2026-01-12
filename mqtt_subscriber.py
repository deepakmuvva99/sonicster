import paho.mqtt.client as mqtt

def on_message(client, userdata, msg):
    print("Received:", msg.payload.decode())

client = mqtt.Client()
client.connect("test.mosquitto.org", 1883, 60)
client.subscribe("sonicster/industrial/fan")
client.on_message = on_message
client.loop_forever()
